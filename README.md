# Repository assessment

Install this local checkout as an isolated command with uv:

    uv tool install .
    repocheck python-hyper/h11 --saved
    repocheck

Run the install command in the checkout once, then use repocheck from any directory. If the command is not on PATH, run uv tool update-shell and reopen your terminal. Python 3.13 or later is required and uv can manage it. No environment activation is needed. pipx install . is an alternative isolated route.

This implementation is on a review branch. Do not assume the team's remote main or hosted website already includes these changes.

## Use the tool

    repocheck OWNER/REPO
    repocheck https://github.com/python-hyper/h11 --saved --tui
    repocheck python-hyper/h11 --saved --section sources
    repocheck openclaw/openclaw --saved --section activity --page 1
    repocheck anthropics/skills --saved --json

Bare repocheck opens repository entry in an interactive terminal. In the TUI, 1-6 select sections, N/Space and P move between pages, R assesses another repository, and Q quits. Resizing takes effect at the next keypress. Noninteractive calls never prompt. original-repo-detector remains an alias with --saved, --details, --section, --page, --features, --token, and --json compatibility.

The default output gives identity, actual model result when available, a few observations, material limitations, and commands for deeper sections. A high or low score is a model result, not a command failure.

The score reflects similarity to our known-good examples and does not guarantee safety. It is logistic regression agreement with the supplied good/uncertain labels. The preserved model is zara-label-agreement-v1. It ships with fitted training medians, scaling parameters, coefficients, intercept, and the 0.5 decision threshold. No user-side training is needed.

## Saved and live data

--saved uses packaged feature rows and historical research without GitHub calls. The temporal 90-day observations end October 14, 2026 UTC; pilot dates and feature-availability times are preserved individually. Final-CSV collection times are unavailable. Training rows and held-out rows are labeled.

Live mode reads GitHub identity/provenance metadata, release-state evidence, and README change dates. It continues to use saved modeling rows when available. Automatic collection of all 11 model inputs for arbitrary repositories is pending. For unseen repositories, a partial prediction uses available basic metadata and lists every median-filled field. This sparse-input mode has not been evaluated. See [the live feature mapping](docs/live-feature-mapping.md).

Supply new, definition-compatible measurements through --features FILE. The JSON object must contain repo, source, and features. Every declared feature must appear, using null for missing values. The model never infers a missing measurement from prose or a label.

## Authentication

Help, launch, and --saved require no token. Public metadata can work anonymously, subject to GitHub limits. Prefer GITHUB_TOKEN over --token to avoid placing credentials in command history.

PowerShell:

    $env:GITHUB_TOKEN = "YOUR_TOKEN"
    repocheck python-hyper/h11

macOS/Linux:

    export GITHUB_TOKEN="YOUR_TOKEN"
    repocheck python-hyper/h11

Credentials are kept out of reports and source. Never commit environment files.

## Local website

The website preserves Elizabeth's design, charts, and relationship map. Its model panel shows the actual shared Python result, feature contributions, availability, model version, and evidence.

In one terminal:

    repocheck-web

In a second terminal:

    cd website
    npm ci
    npm run dev

Open the localhost URL printed by Vite. /api requests proxy to the Python server on 127.0.0.1:8765. Packaged historical evidence is selected by default for a reproducible demo. The live checkbox option updates metadata and release evidence, not all model features. For hosting, route /api to this Python service in the deployment environment. No deployment was performed.

## Sources and backend

Sources preserves pinned manifests and relationship maps and links relevant commit-pinned research. Methodology explains the studies and approach. The central registry can be updated without editing renderers. Research references are context, historical examples are labeled, and live evidence is identified separately.

The backend reads GitHub fork/template metadata and README commit dates. Documentation relationships use saved reviewed README excerpts with pinned links. It never downloads or executes repository code. The CLI, TUI, and website call one Python assessment function.

See [source maintenance](docs/research-sources.md) for registry updates and explicit local reference verification.

## Agents and output

    repocheck python-hyper/h11 --saved --terse

Use --terse for a one-line assessment and --json for the full structured report.
Combine --json --terse for a single JSON line with the repository, status, score, predicted label, dataset role, and missing inputs.

    repocheck python-hyper/h11 --saved --json
    repocheck python-hyper/h11 --saved --section score
    repocheck python-hyper/h11 --saved --section sources

--json emits schema version 1.0 and the complete assessment, references, coverage, and next commands on stdout. Diagnostics go to stderr. Exit 0 means available assessment, 3 partial/unscored evidence, 1 execution/input failure, 2 command syntax/no repository noninteractively, and 4 GitHub 404/private/inaccessible.

See [the shared API and JSON contract](docs/assessment-contract.md). Python callers use gh_signals.assessment.assess_repository. Website callers use POST /api/assessment with repo and saved fields, plus optional feature_document. A token can be supplied in X-GitHub-Token or the server environment.

## Windows launch and standalone builds

[Open-RepoCheck.cmd](packaging/Open-RepoCheck.cmd) launches an installed command or adjacent standalone executable and keeps errors visible. It requires an installed command or a built executable. The [build guide](docs/windows-build.md) provides the reproducible PyInstaller configuration. A standalone build must be verified on the target OS before sharing.

## Developer setup

    uv sync --locked --all-groups
    uv run pytest
    uv run ruff format --check src tests tools packaging/entry.py
    uv run ruff check src tests tools packaging/entry.py
    uv run ty check src tests tools packaging/entry.py

The existing notebooks have additional research dependencies and diagnostics outside the runtime source. Keep unrelated notebook changes out of this implementation.

## Final demo in 30-60 seconds

Open with this demo. Enlarge the terminal font until the back row can read the score. Start with the h11 summary, then open Sources and show one dependency declaration. Paste these pinned manifests into meeting chat before the demo ends: [httpcore](https://github.com/encode/httpcore/blob/d1e17c53993fb5f3bfafedcd5aaca52a7264f0ed/pyproject.toml) and [uvicorn](https://github.com/Kludex/uvicorn/blob/a382dad7c569484cb5e59ba423edf38c8b0b39aa/pyproject.toml).

    repocheck python-hyper/h11 --saved
    repocheck python-hyper/h11 --saved --section score --page 1
    repocheck python-hyper/h11 --saved --section sources --page 1

Explain that h11 is a training example, the input row is saved, and its historical zero-count window is separate from final-CSV recency. Open a pinned dependency link. To show a disagreement on held-out data:

    repocheck anthropics/skills --saved --section score --page 1

Model artifacts and evaluation describe one selected dataset and split. Missing release ages retain the evaluated median treatment. Uncertain labels do not assert maliciousness. Selected studies and uneven collection can limit generalization.

Team repository: https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals

Ethan's findings: https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/tree/ethan/findings/ethan-website-findings

Previously deployed website: https://original-repo-detector-microsoft-3b.vercel.app/

The hosted website is separate from the local implementation on this branch.

