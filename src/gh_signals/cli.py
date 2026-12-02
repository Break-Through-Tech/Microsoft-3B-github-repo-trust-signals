"""Progressive-disclosure CLI and interactive entry point for people and agents."""

import argparse
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
from typing import Any

from gh_signals.assessment import LookupError, assess_repository, canonical_repo
from gh_signals.render import render_section, render_summary
from gh_signals.tui import run_tui

SECTIONS = ("score", "activity", "sources", "findings", "methodology")


def _command(repo: str, saved: bool, feature_path: str | None = None) -> str:
    installed = shutil.which("repocheck")
    if getattr(sys, "frozen", False):
        parts = [sys.executable, repo]
    elif installed:
        parts = [installed, repo]
    else:
        parts = [sys.executable, "-m", "gh_signals.cli", repo]
    if saved:
        parts.append("--saved")
    if feature_path:
        parts += ["--features", str(Path(feature_path).resolve())]
    if sys.platform == "win32":
        command = subprocess.list2cmdline(parts)
        return "& " + command if command.startswith('"') else command
    return shlex.join(parts)


def main(argv: list[str] | None = None) -> int:
    """Return documented process status without conflating low scores with errors."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(
        prog="repocheck", description="Assess GitHub metadata and packaged model evidence."
    )
    parser.add_argument("repo", nargs="?", help="OWNER/REPO or a github.com repository URL")
    parser.add_argument("--saved", action="store_true", help="Use packaged historical inputs without GitHub calls.")
    parser.add_argument("--terse", action="store_true", help="Print one plain-text assessment line.")
    parser.add_argument("--json", action="store_true", help="Emit schema-versioned JSON only on stdout.")
    parser.add_argument("--tui", action="store_true", help="Open the interactive evidence explorer.")
    parser.add_argument("--details", action="store_true", help="Show the model and all evidence sections.")
    parser.add_argument("--section", choices=SECTIONS)
    parser.add_argument("--page", type=int, help="Show a fixed 20-line detail page, starting at 1.")
    parser.add_argument("--features", metavar="FILE", help="JSON with repo, source, and the 11 model features.")
    parser.add_argument("--token", help="GitHub token; prefer GITHUB_TOKEN to avoid shell-history exposure.")
    args = parser.parse_args(argv)
    interactive = sys.stdin.isatty() and sys.stdout.isatty()
    if args.json and (args.tui or args.page is not None):
        parser.error("--json cannot be combined with --tui or --page.")
    if args.tui and (not interactive or args.page is not None):
        parser.error("--tui needs an interactive terminal; use --section and --page in scripts.")
    if args.page is not None and args.page < 1:
        parser.error("--page must be a positive integer.")
    if args.repo is None:
        if not interactive or args.json or args.terse or args.section or args.details or args.features or args.page:
            parser.print_help(sys.stderr)
            return 2
        while True:
            try:
                entered = input("Repository (OWNER/REPO or GitHub URL; blank exits): ").strip()
                if not entered:
                    return 0
                args.repo = canonical_repo(entered)
                args.tui = True
                break
            except ValueError as error:
                print(error, file=sys.stderr)
            except (EOFError, KeyboardInterrupt):
                return 0
    try:
        document: dict[str, Any] | None = None
        if args.features:
            with Path(args.features).open(encoding="utf-8-sig") as handle:
                document = json.load(handle)
            if not isinstance(document, dict):
                raise ValueError("Feature JSON must be an object with repo and features.")
        import os

        token = args.token or os.environ.get("GITHUB_TOKEN")
        result = assess_repository(args.repo, saved=args.saved, token=token, feature_document=document)
        command = _command(result["repo"], args.saved, args.features)
        result["next_commands"] = {key: command + f" --section {key}" for key in SECTIONS} | {
            "json": command + " --json"
        }
        if args.json:
            if args.terse:
                model = result["assessment"]
                compact = {key: result[key] for key in ("schema_version", "repo", "status")}
                compact.update(
                    {
                        key: model.get(key)
                        for key in ("score_0_100", "predicted_label", "evaluation_role", "missing_inputs")
                    }
                )
                if model.get("reason"):
                    compact["reason"] = model["reason"]
                print(json.dumps(compact, separators=(",", ":"), allow_nan=False))
            else:
                print(json.dumps(result, indent=2, allow_nan=False))
        elif args.terse:
            model = result["assessment"]
            verdict = (
                f"label agreement {model['score_0_100']}/100 ({model['evaluation_role']})"
                if model["status"] == "available"
                else model["reason"]
            )
            print(f"{result['repo']} | {result['status']} | {verdict}")
        elif args.tui:

            def lookup(repo: str) -> dict[str, Any]:
                try:
                    return assess_repository(repo, saved=args.saved, token=token)
                except LookupError as error:
                    raise RuntimeError(str(error)) from error

            run_tui(result, lookup, lambda repo: _command(repo, args.saved), args.section)
        elif args.section or args.details or args.page:
            sections = [args.section] if args.section else (list(SECTIONS) if args.details else ["activity"])
            text = "\n\n".join(render_section(result, section) for section in sections)
            if args.page:
                lines = text.splitlines()
                total = max(1, (len(lines) + 19) // 20)
                if args.page > total:
                    raise ValueError(f"Page {args.page} is unavailable; this report has {total} pages.")
                print(f"Page {args.page}/{total}")
                print("\n".join(lines[(args.page - 1) * 20 : args.page * 20]))
                if args.page < total:
                    suffix = (
                        f" --section {args.section}"
                        if args.section
                        else " --details"
                        if args.details
                        else " --section activity"
                    )
                    print(f"\nNext: {command}{suffix} --page {args.page + 1}")
            else:
                print(text)
        else:
            print(render_summary(result, command))
        return 0 if result["status"] == "complete" else 3
    except (ValueError, OSError, LookupError) as error:
        print(str(error), file=sys.stderr)
        if args.json:
            print(json.dumps({"schema_version": "1.0", "status": "error", "error": str(error)}))
        return 4 if isinstance(error, LookupError) and error.status == 404 else 1


if __name__ == "__main__":
    raise SystemExit(main())
