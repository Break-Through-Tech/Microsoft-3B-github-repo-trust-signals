"""Report collection and evaluation risks without fitting or changing a model."""

from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
from typing import Any

from gh_signals.model import saved_model
from gh_signals.resources import read_resource


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    with (root / "data/repo_labels_final.csv").open(encoding="utf-8-sig", newline="") as handle:
        labels = {row["repo"].lower(): row["label"] for row in csv.DictReader(handle)}
    model = read_resource("assessment_model.json")
    rows = read_resource("assessment_features.json")
    groups: dict[str, list[str]] = defaultdict(list)
    for repo, row in rows.items():
        groups[json.dumps(row["values"])].append(repo)
    duplicates = [names for names in groups.values() if len(names) > 1]
    by_label = {}
    for label in ("good", "uncertain"):
        selected = [repo for repo in rows if labels[repo] == label]
        by_label[label] = {
            "rows": len(selected),
            "missing_counts": {
                feature: sum(rows[repo]["values"][i] is None for repo in selected)
                for i, feature in enumerate(model["feature_names"])
            },
            "forks_checked_values": dict(
                Counter(str(rows[repo]["values"][model["feature_names"].index("forks_checked")]) for repo in selected)
            ),
        }
    scores = {repo: saved_model(repo) for repo in rows}
    holdout = [name for name, row in rows.items() if row["evaluation_role"] == "holdout"]
    disagreements = [
        {
            "repo": name,
            "label": labels[name],
            "prediction": scores[name]["predicted_label"],
            "score_0_100": scores[name]["score_0_100"],
        }
        for name in holdout
        if scores[name]["predicted_label"] != labels[name]
    ]
    audit: dict[str, Any] = {
        "model_sha256": hashlib.sha256(
            (root / "src/gh_signals/resources/assessment_model.json").read_bytes()
        ).hexdigest(),
        "action": "Diagnostic only; no model was refitted or feature removed.",
        "suspect_collection_input": "forks_checked",
        "train_holdout_overlap": sorted(set(model["train_repositories"]) & set(model["holdout_repositories"])),
        "identical_feature_row_groups": duplicates,
        "by_label": by_label,
        "heldout_brier_score": sum(
            (scores[name]["probability_good_label"] - int(labels[name] == "good")) ** 2 for name in holdout
        )
        / len(holdout),
        "holdout_disagreements": disagreements,
        "recommended_separate_experiment": [
            "Use identical held-out identities when testing removal of forks_checked.",
            "Fit missing-value handling only on training folds; examine release absence separately from retrieval failure.",
            "Audit label/source cohort selection and related repositories before claiming generalization.",
            "Evaluate independently sourced repositories and probability calibration before deployment ranking claims.",
        ],
    }
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
