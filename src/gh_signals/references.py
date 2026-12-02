"""Select curated methodology references separately from repository evidence."""

from typing import Any

from gh_signals.resources import read_resource


def registry() -> list[dict[str, Any]]:
    """Return curated references without scanning remote branches."""
    return read_resource("source_registry.json")["sources"]


def relevant_references(repo: str, model: dict[str, Any], research: dict[str, Any]) -> list[dict[str, Any]]:
    """Choose sources related to observed evidence or important model inputs."""
    topics = {"label_selection"} if model["status"] == "available" else set()
    top_features = {row["feature"] for row in model["contributions"][:3]}
    if "repo_age_days" in top_features:
        topics.add("age")
    if "contributor_count" in top_features:
        topics.add("contributors")
    if top_features.intersection({"days_since_last_commit", "days_since_last_release", "release_count"}):
        topics.add("activity")
    if research["metrics"]:
        topics.add("coverage")
    if research["downstream"]:
        topics.add("downstream")
    if research.get("provenance"):
        topics.add("provenance")
    if repo in {"openclaw/openclaw", "deepseek-ai/deepseek-r1", "morluto/rea"}:
        topics.add("temporal")
    return [source for source in registry() if set(source["topics"]).intersection(topics)]
