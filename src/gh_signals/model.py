"""Apply the existing fitted logistic regression and preprocessing."""

from collections.abc import Mapping
import hashlib
import json
import math
from typing import Any

from gh_signals.resources import read_resource

SCORE_MEANING = "The score reflects similarity to our known-good examples and does not guarantee safety."


def predict_features(
    features: Mapping[str, float | int | None],
    *,
    source: str = "Supplied feature row",
    role: str = "external_input",
) -> dict[str, Any]:
    """Score exactly the declared inputs using preserved training parameters."""
    model = read_resource("assessment_model.json")
    names: list[str] = model["feature_names"]
    if set(features) != set(names):
        missing = sorted(set(names) - set(features))
        extra = sorted(set(features) - set(names))
        raise ValueError(f"Feature names differ from model contract. Missing: {missing}. Unexpected: {extra}.")
    if all(value is None for value in features.values()):
        return unavailable_model("No model input was observed.")
    for name, value in features.items():
        if value is None:
            continue
        if isinstance(value, bool) or not isinstance(value, int | float) or not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be a finite nonnegative number or null.")
        if name in {"archived", "has_license"} and value not in (0, 1):
            raise ValueError(f"{name} must be 0, 1, or null.")
        if name == "active_fork_ratio" and value > 1:
            raise ValueError("active_fork_ratio must be between 0 and 1.")
    contributions: list[dict[str, Any]] = []
    for index, name in enumerate(names):
        raw = features[name]
        used = model["imputation_medians"][index] if raw is None else raw
        contribution = (
            (used - model["scaler_mean"][index]) / model["scaler_scale"][index] * model["coefficients"][index]
        )
        contributions.append(
            {
                "feature": name,
                "observed_value": raw,
                "used_value": used,
                "imputed": raw is None,
                "contribution_log_odds": contribution,
            }
        )
    logit = model["intercept"] + sum(item["contribution_log_odds"] for item in contributions)
    probability = 1 / (1 + math.exp(-logit)) if logit >= 0 else math.exp(logit) / (1 + math.exp(logit))
    return {
        "status": "available",
        "kind": "logistic_regression",
        "model_version": model["model_version"],
        "meaning": SCORE_MEANING,
        "score_0_100": round(probability * 100, 1),
        "probability_good_label": probability,
        "predicted_label": "good" if probability >= model["decision_threshold"] else "uncertain",
        "evaluation_role": role,
        "input_source": source,
        "input_sha256": hashlib.sha256(
            json.dumps(dict(features), sort_keys=True, allow_nan=False).encode()
        ).hexdigest(),
        "features": dict(features),
        "missing_inputs": [row["feature"] for row in contributions if row["imputed"]],
        "contributions": sorted(contributions, key=lambda row: abs(row["contribution_log_odds"]), reverse=True),
        "heldout_metrics": model["metrics"],
        "limitations": [
            "The random split can retain selection and related-project effects.",
            "An external input role does not certify independence from training.",
            "Per-feature collection timestamps and complete collection provenance are unavailable in the final CSV.",
            "Missing values use the original training medians; release-state evidence does not change imputation.",
            "forks_checked is a collection-effort input; its predictive effect requires a separate ablation review.",
            "High probabilities are uncalibrated label-agreement outputs, not a validated safety ranking.",
        ],
    }


def unavailable_model(reason: str) -> dict[str, Any]:
    """Return an explicit unavailable assessment, without a fabricated score."""
    return {
        "status": "unavailable",
        "kind": "logistic_regression",
        "reason": reason,
        "model_version": read_resource("assessment_model.json")["model_version"],
        "score_0_100": None,
        "meaning": SCORE_MEANING,
        "features": {},
        "missing_inputs": [],
        "contributions": [],
    }


def saved_model(repo: str) -> dict[str, Any]:
    """Predict from the packaged row; no training or live-feature inference occurs."""
    row = read_resource("assessment_features.json").get(repo.lower())
    if row is None:
        return unavailable_model("No saved model row. Supply the 11 measurements with --features FILE.")
    names = read_resource("assessment_model.json")["feature_names"]
    result = predict_features(
        dict(zip(names, row["values"], strict=True)), source="Saved repo_featuresFINAL.csv", role=row["evaluation_role"]
    )
    result["dataset_sha256"] = read_resource("assessment_model.json")["source_sha256"]["repo_featuresFINAL.csv"]
    return result
