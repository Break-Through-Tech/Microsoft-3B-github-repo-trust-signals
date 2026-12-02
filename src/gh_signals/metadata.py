"""Bounded public GitHub metadata reads; no repository contents are downloaded."""

from datetime import UTC, datetime
from typing import Any

import aiohttp


class LookupError(Exception):
    """A GitHub metadata operation failed."""

    def __init__(self, message: str, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status


async def fetch_metadata(repo: str, token: str | None = None) -> dict[str, Any]:
    """Read identity, release state, and README change date with a bounded timeout."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "repocheck", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    base = f"https://api.github.com/repos/{repo}"
    calls = 0

    async with aiohttp.ClientSession(headers=headers, timeout=aiohttp.ClientTimeout(total=15)) as session:

        async def get(url: str) -> Any:
            nonlocal calls
            calls += 1
            async with session.get(url) as response:
                if response.status != 200:
                    raise LookupError(
                        f"GitHub returned {response.status}; check access, spelling, or rate limits.", response.status
                    )
                return await response.json()

        try:
            record = await get(base)
        except (aiohttp.ClientError, TimeoutError) as error:
            raise LookupError("GitHub could not be reached. Retry, or use --saved for packaged examples.") from error
        fetched_at = datetime.now(UTC).isoformat()
        try:
            releases = await get(base + "/releases?per_page=1")
            if not isinstance(releases, list):
                raise ValueError("Invalid release response")
            if not releases:
                release = {
                    "status": "no_published_releases",
                    "basis": "live_public_releases",
                    "days_since_last_release": None,
                }
            elif releases[0].get("published_at"):
                date = datetime.fromisoformat(releases[0]["published_at"].replace("Z", "+00:00"))
                release = {
                    "status": "measured",
                    "basis": "live_public_releases",
                    "days_since_last_release": (datetime.now(UTC) - date).total_seconds() / 86400,
                    "published_at": releases[0]["published_at"],
                    "url": releases[0].get("html_url"),
                }
            else:
                release = {"status": "unavailable", "basis": "release_date_missing", "days_since_last_release": None}
        except (LookupError, aiohttp.ClientError, TimeoutError, ValueError, TypeError):
            release = {"status": "unavailable", "basis": "retrieval_failed", "days_since_last_release": None}
        release.update({"source_url": base + "/releases", "observed_at": fetched_at})
        readme_date = None
        try:
            for path in ("README.md", "readme.md"):
                commits = await get(base + f"/commits?path={path}&per_page=1")
                if commits:
                    dates = commits[0].get("commit", {})
                    readme_date = dates.get("author", {}).get("date") or dates.get("committer", {}).get("date")
                    break
        except (LookupError, aiohttp.ClientError, TimeoutError, TypeError, KeyError):
            pass
    return {
        "record": record,
        "release": release,
        "readme_changed_at": readme_date,
        "fetched_at": fetched_at,
        "api_calls": calls,
    }
