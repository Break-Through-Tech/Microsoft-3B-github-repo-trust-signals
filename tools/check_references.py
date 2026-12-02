"""Verify curated reference paths against an explicitly supplied local Git checkout."""

import argparse
import json
from pathlib import Path
import subprocess

from gh_signals.references import registry


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", type=Path, required=True, help="Team repo with the referenced commits fetched.")
    args = parser.parse_args()
    checked = []
    for source in registry():
        result = subprocess.run(
            ["git", "-C", str(args.checkout), "cat-file", "-e", f"{source['commit']}:{source['path']}"],
            capture_output=True,
            check=False,
        )
        checked.append(
            {
                "id": source["id"],
                "status": "available" if result.returncode == 0 else "unavailable",
                "commit": source["commit"],
                "path": source["path"],
            }
        )
    print(json.dumps(checked, indent=2))
    return 0 if all(item["status"] == "available" for item in checked) else 1


if __name__ == "__main__":
    raise SystemExit(main())
