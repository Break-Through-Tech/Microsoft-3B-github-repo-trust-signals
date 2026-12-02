"""Text views of the shared assessment; no model or collection logic."""

from typing import Any

from gh_signals.resources import read_resource


def _heading(text: str) -> list[str]:
    return ["", text, "-" * len(text)]


def render_summary(result: dict[str, Any], command: str = "repocheck") -> str:
    """Keep default output concise and include progressive-disclosure commands."""
    model = result["assessment"]
    lines = [result["repo"]]
    if model["status"] == "available":
        lines += [
            (
                f"Logistic regression: {model['score_0_100']}/100 toward good label "
                f"({model['model_version']}; {model['evaluation_role']})."
            ),
            model["meaning"],
        ]
    else:
        lines.append(f"Model unavailable: {model['reason']}")
    lines += result["observations"][:2]
    lines.append(result["provenance"]["detail"])
    lines.append("Model inputs: " + model.get("input_source", "unavailable") + ".")
    if model.get("missing_inputs"):
        lines.append("Training-median imputation: " + ", ".join(model["missing_inputs"]) + ".")
    lines.append("Saved input collection dates are unavailable; historical research windows remain explicit.")
    lines += [
        "",
        "Explore",
        f"  {command} --section score",
        f"  {command} --section sources",
        f"  {command} --section methodology --page 1",
        f"  {command} --json",
    ]
    return "\n".join(lines)


def render_section(result: dict[str, Any], section: str) -> str:
    """Render evidence, research, or model detail from one loaded result."""
    model, research = result["assessment"], result["research"]
    lines = [result["repo"], section.capitalize()]
    if section == "score":
        if model["status"] != "available":
            return "\n".join([*lines, model["reason"]])
        lines += [
            f"Logistic regression: {model['score_0_100']}/100; version {model['model_version']}.",
            model["meaning"],
            f"Dataset role: {model['evaluation_role']}.",
            f"Input: {model['input_source']}.",
            f"Intercept: {read_resource('assessment_model.json')['intercept']:+.4f} log odds of good label.",
        ]
        for row in model["contributions"]:
            used = f" (training median {row['used_value']:.3f} used)" if row["imputed"] else ""
            value = row["observed_value"] if row["observed_value"] is not None else "unavailable"
            lines += [
                f"\n{row['feature']}: {value}{used}",
                f"  Contribution: {row['contribution_log_odds']:+.4f} log odds.",
            ]
        lines += _heading("Limitations") + result["limitations"]
    elif section == "activity":
        for metric in research["metrics"]:
            value = metric["value"] if metric["value"] is not None else "unavailable"
            lines += [
                f"\n{metric['feature_name'].removeprefix('temporal__')}: {value}",
                f"  Coverage: {metric['coverage_status']}",
                f"  UTC interval: [{metric['window_start_utc']}, {metric['window_end_exclusive_utc']})",
                f"  Available at: {metric['feature_available_at_utc']}",
            ]
        if research["activity_lower_bound"] is not None:
            lines.append(f"Observed 90-day lower bound: {research['activity_lower_bound']}.")
        if not research["metrics"]:
            lines.append("No separate temporal pilot for this repository.")
        lines += _heading("Model measurements")
        for key, value in model["features"].items():
            if any(word in key for word in ("days", "release", "merged", "fork")):
                lines.append(f"{key}: {value if value is not None else 'unavailable'}")
        release = result["release_data"]["model_inputs"]
        lines += [
            *_heading("Release evidence"),
            f"Model-row state: {release['status']} ({release['basis']}).",
            release["limitation"],
        ]
        live = result["release_data"]["live_observation"]
        if live:
            lines += [f"Live release state: {live['status']} ({live['basis']}).", live["source_url"]]
        lines.append(result["release_data"]["preprocessing"])
    elif section == "sources":
        if result["relationships"]:
            lines += _heading("Relationship map")
        for edge in result["relationships"]:
            arrow = ". . >" if edge["style"] == "dotted" else "---->"
            lines += [
                f"[{edge['from']}]",
                f"   | {edge['kind'].replace('_', ' ')} ({edge['evidence_type']})",
                f"   {arrow} [{edge['to']}]",
                f"   Evidence: {edge['url']}",
                "",
            ]
        lines += _heading("Evidence about this repository")
        if not result["evidence_sources"]:
            lines.append("No relationship or live metadata citation in this lookup.")
        for source in result["evidence_sources"]:
            lines += [f"{source['title']} ({source['evidence_type']})", source["claim"], source["url"], ""]
        for metric in research["metrics"]:
            if metric.get("head_sha"):
                lines.append(f"Frozen head: https://github.com/{result['repo']}/commit/{metric['head_sha']}")
                break
        if model["status"] == "available":
            lines += [f"Model-row source: {model['input_source']}", f"Input SHA-256: {model['input_sha256']}"]
        lines.append("Dependency declarations establish declared use; downstream adoption volume remains unmeasured.")
    elif section in {"findings", "methodology"}:
        sources = result["methodology"] if section == "methodology" else result["sources"]
        if section == "findings":
            lines.append("These studies explain how to interpret the available repository evidence.")
            lines += _heading("Study context relevant to available evidence")
        for source in sources:
            lines += [
                f"\n{source['title']}",
                source["description"],
                f"Limit: {source['limitation']}",
                f"Type: {source['source_type']}; {source['availability']}",
                source["url"],
            ]
    else:
        raise ValueError(f"Unknown section: {section}")
    return "\n".join(lines)
