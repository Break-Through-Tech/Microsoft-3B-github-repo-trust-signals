"""One assessment engine consumed by the CLI, TUI, and local website service."""

import asyncio
from datetime import UTC, datetime
import re
from typing import Any
from urllib.parse import urlparse

from gh_signals.metadata import LookupError, fetch_metadata
from gh_signals.model import predict_features, saved_model
from gh_signals.references import registry, relevant_references
from gh_signals.resources import read_resource

SCHEMA_VERSION = "1.0"


def canonical_repo(raw: str) -> str:
    """Accept a GitHub repository URL or an exact owner/name pair."""
    value = raw.strip()
    if value.startswith(("https://", "http://")):
        url = urlparse(value)
        if url.hostname != "github.com" or url.username or url.password:
            raise ValueError("Use a github.com repository URL or OWNER/REPO.")
        parts = url.path.strip("/").split("/")
        if len(parts) < 2:
            raise ValueError("The GitHub URL needs an owner and repository.")
        value = "/".join(parts[:2])
    value = value.removesuffix("/").removesuffix(".git")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]+", value):
        raise ValueError("Enter OWNER/REPO, for example python-hyper/h11.")
    if value.split("/")[1] in {".", ".."}:
        raise ValueError("Enter a repository name after the owner.")
    return value.lower()


def repository_research(repo: str, github_id: int | None = None) -> dict[str, Any]:
    """Select saved evidence, matching live identities by numeric ID where available."""
    data = read_resource("research_data.json")
    candidates = [row for row in data["activity"] if row["repo_id"].lower() == repo]
    provenance = next((row for row in data["provenance"] if row["canonical_full_name"].lower() == repo), None)
    if github_id is not None:
        candidates = [row for row in data["activity"] if str(row["github_repo_id"]) == str(github_id)]
        provenance = next((row for row in data["provenance"] if str(row["repo_id"]) == str(github_id)), None)
    metrics = [
        {
            **row,
            "value": None if row["value"] == "" else float(row["value"]),
            "model_approved": row["model_approved"] in (True, "True"),
        }
        for row in candidates
    ]
    screen = next(
        (
            row
            for row in data["screen"]
            if (
                str(row["repo_id"]) == str(github_id)
                if github_id is not None
                else row["canonical_full_name"].lower() == repo
            )
        ),
        {},
    )
    downstream = [
        row for row in data["adoption"] if row["candidate"].lower() == screen.get("canonical_full_name", "").lower()
    ]
    return {
        "metrics": metrics,
        "activity_lower_bound": screen.get("observed_lower_bound"),
        "provenance": provenance,
        "downstream": downstream,
    }


def saved_release_state(features: dict[str, Any]) -> dict[str, Any]:
    """Distinguish a reported zero-release count from an unknown release age."""
    count, age = features.get("release_count"), features.get("days_since_last_release")
    if count == 0:
        return {
            "status": "no_published_releases",
            "basis": "saved_reported_release_count_zero",
            "days_since_last_release": None,
            "limitation": "The CSV reports zero releases; exhaustive live retrieval has not been verified.",
        }
    if age is not None:
        return {
            "status": "measured",
            "basis": "saved_release_age",
            "days_since_last_release": age,
            "limitation": "Collection time and publication source are unavailable in the CSV.",
        }
    return {
        "status": "unavailable",
        "basis": "saved_age_missing",
        "days_since_last_release": None,
        "limitation": "A missing age alone cannot establish that no release exists.",
    }


def _edges(repo: str, record: dict[str, Any], research: dict[str, Any]) -> list[dict[str, Any]]:
    edges = []
    saved = research["provenance"] or {}
    parent = (record.get("parent") or {}).get("full_name") or saved.get("parent")
    template = (record.get("template_repository") or {}).get("full_name")
    if parent:
        edges.append(
            {
                "from": parent,
                "to": repo,
                "style": "solid",
                "kind": "recorded_fork",
                "url": record.get("html_url", f"https://github.com/{repo}"),
                "evidence_type": "live" if record else "historical",
            }
        )
    if template:
        edges.append(
            {
                "from": template,
                "to": repo,
                "style": "template",
                "kind": "recorded_template",
                "url": record["html_url"],
                "evidence_type": "live",
            }
        )
    if saved.get("reference"):
        edges.append(
            {
                "from": saved["reference"],
                "to": repo,
                "style": "dotted",
                "kind": "documented_alternative",
                "url": saved["readme_url"],
                "evidence_type": "historical",
            }
        )
    for row in research["downstream"]:
        edges.append(
            {
                "from": row["source_repository_requested"],
                "to": repo,
                "style": "dotted",
                "kind": row["evidence_kind"],
                "url": row["source_url"],
                "evidence_type": "historical",
            }
        )
    return edges


def assess_repository(
    repo: str,
    *,
    saved: bool = False,
    token: str | None = None,
    feature_document: dict[str, Any] | None = None,
    metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Produce the complete versioned assessment without training or interface logic."""
    key = canonical_repo(repo)
    lookup = metadata
    if lookup is None and not saved:
        lookup = asyncio.run(fetch_metadata(key, token))
    record: dict[str, Any] = lookup["record"] if lookup else {}
    key = canonical_repo(record.get("full_name", key))
    research = repository_research(key, record.get("id"))
    if feature_document is not None:
        if canonical_repo(str(feature_document.get("repo", ""))) != key:
            raise ValueError("Feature file repository must match the requested repository.")
        features = feature_document.get("features")
        if not isinstance(features, dict):
            raise ValueError("Feature file needs a features object with all 11 model fields, using null for missing.")
        model = predict_features(features, source=str(feature_document.get("source") or "Supplied feature file"))
    else:
        model = saved_model(key)
    live_partial = False
    if record and lookup and model["status"] == "unavailable" and feature_document is None:
        fields = dict.fromkeys(read_resource("assessment_model.json")["feature_names"])
        if isinstance(record.get("archived"), bool):
            fields["archived"] = int(record["archived"])
        if "license" in record:
            fields["has_license"] = int(record["license"] is not None)
        if record.get("created_at"):
            fields["repo_age_days"] = (
                datetime.fromisoformat(lookup["fetched_at"]) - datetime.fromisoformat(record["created_at"])
            ).days
        live_partial = any(value is not None for value in fields.values())
        if live_partial:
            model = predict_features(fields, source="Partial live GitHub repository metadata", role="live_partial")
            model["limitations"].insert(
                0,
                "Only basic live metadata was mapped. Other inputs use training medians. This sparse-input prediction has no independent validation.",
            )
    releases = {
        "model_inputs": saved_release_state(model["features"]),
        "live_observation": lookup["release"] if lookup else None,
        "preprocessing": "The original model medians are preserved. Evidence states do not modify its inputs.",
    }
    edges = _edges(key, record, research)
    if record:
        parent = (record.get("parent") or {}).get("full_name")
        template = (record.get("template_repository") or {}).get("full_name")
        kind = "fork" if record.get("fork") and parent else "template" if template else "no_recorded_parent"
        detail = (
            f"GitHub records a fork of {parent}."
            if kind == "fork"
            else (
                f"GitHub records generation from {template}."
                if template
                else "GitHub records no fork parent or template source. Other origins may remain undocumented."
            )
        )
    else:
        kind, detail = "saved_only", "Live repository provenance was not requested."
    provenance = {"classification": kind, "detail": detail, "evidence_type": "live" if record else "historical"}
    observations = []
    for metric in research["metrics"]:
        if metric["feature_name"] == "temporal__nonmerge_commits_90d":
            count = metric["value"]
            if count is None:
                observations.append(
                    f"At least {research['activity_lower_bound']} non-merge commits observed; exact count unavailable."
                )
            else:
                observations.append(f"{int(count)} non-merge commits in the saved 90-day window.")
    if research["downstream"]:
        observations.append(f"{len(research['downstream'])} pinned downstream dependency sources.")
    if research["provenance"] and research["provenance"].get("review_note"):
        observations.append(research["provenance"]["review_note"])
    limitations = list(model.get("limitations", []))
    if saved:
        limitations.append(
            "Saved measurements and research are historical; CSV feature collection dates are unavailable."
        )
    else:
        limitations.append(
            "Live GitHub metadata is separate from saved modeling inputs; automatic 11-feature collection is pending."
        )
    if model["status"] != "available":
        limitations.append(model["reason"])
    if research["metrics"]:
        limitations.append("Temporal pilot windows and final-CSV feature collection times differ.")
    release_unavailable = bool(lookup and lookup["release"]["status"] == "unavailable")
    if release_unavailable:
        limitations.append("The live release observation is unavailable; model inputs remain unchanged.")
    sources = relevant_references(key, model, research)
    result = {
        "schema_version": SCHEMA_VERSION,
        "repo": key,
        "identity": {"full_name": key, "github_id": record.get("id"), "url": f"https://github.com/{key}"},
        "mode": "saved" if saved else "live_metadata",
        "status": "complete"
        if model["status"] == "available" and not live_partial and not release_unavailable
        else "partial",
        "assessment": model,
        "heuristic_score": None,
        "provenance": provenance,
        "research": research,
        "observations": observations,
        "relationships": edges,
        "release_data": releases,
        "metadata": record,
        "metadata_observed_at": lookup.get("fetched_at") if lookup else None,
        "api_calls": lookup.get("api_calls", 0) if lookup else 0,
        "sources": sources,
        "methodology": registry(),
        "limitations": limitations,
        "generated_at": datetime.now(UTC).isoformat(),
    }
    result["evidence_sources"] = [
        {
            "title": edge["kind"].replace("_", " "),
            "url": edge["url"],
            "evidence_type": edge["evidence_type"],
            "claim": f"{edge['from']} -> {edge['to']}",
        }
        for edge in edges
    ]
    if record:
        result["evidence_sources"].insert(
            0,
            {
                "title": "GitHub repository record",
                "url": f"https://api.github.com/repos/{key}",
                "evidence_type": "live",
                "claim": detail,
            },
        )
    return result


__all__ = ["LookupError", "assess_repository", "canonical_repo"]
