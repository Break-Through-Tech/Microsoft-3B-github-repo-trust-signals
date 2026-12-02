"""Audit the saved release-count/date cross-tab without network collection."""

import csv
import json
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parents[1] / "data" / "repo_featuresFINAL.csv"
    with source.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    missing = [row for row in rows if not row["days_since_last_release"].strip()]
    zero = [row["repo"] for row in missing if row["release_count"] == "0"]
    positive = [row["repo"] for row in missing if float(row["release_count"]) > 0]
    print(
        json.dumps(
            {
                "rows": len(rows),
                "release_age_present": len(rows) - len(missing),
                "release_age_present_percent": 100 * (len(rows) - len(missing)) / len(rows),
                "age_missing_and_reported_zero_releases": zero,
                "age_missing_despite_positive_release_count": positive,
                "interpretation": "Saved counts do not independently verify exhaustive live release retrieval.",
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
