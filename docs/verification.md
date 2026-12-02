# Local verification

Verified December 2, 2026 on Windows 11 with Python 3.14. The implementation is local on `ethan/assessment-experience`; it has not been pushed or deployed.

## Preserved baseline

The baseline is the latest Downloads/team-assessment-cli-and-website package David liked. The six TUI sections and relationship view remain. The model artifact SHA-256 is b41b704b203619472061d569e88b9769fc8ca10e030ffa8b91c9565e46be9222. All 240 saved rows produce the same result through the saved-row and supplied-feature paths. No model was refitted.

## Passed

- 20 Python tests covering scoring, validation, release states, CLI output and exit codes, shared website results, and simulated TUI navigation.
- Ruff formatting, lint, and ty checks for runtime source, tests, tools, and packaging entry.
- 15 existing website library tests and the Vite production build. These library tests do not replace browser interaction checks of the new report component.
- All 19 curated reference paths exist at their pinned commits in the fetched team checkout.
- Live GitHub metadata lookup for python-hyper/h11 returned a complete report with the preserved saved-input score of 62.2.
- A real HTTP POST to the local Python adapter returned the same saved h11 score.
- PyInstaller Windows executable rebuilt successfully; saved h11 JSON returned 62.2 and an unknown repository returned partial-assessment exit code 3.
- An isolated uv tool installation ran both command aliases from a directory containing spaces without environment activation.

## Limits and remaining work

An interactive browser preview could not reach the separate local development server in this environment. The website build and HTTP adapter were verified independently; visual browser acceptance remains pending. TUI keys were exercised in simulated terminal tests; manual terminal review is still appropriate before presenting. macOS and Linux installation and interaction have not been verified.

Repository-wide ty reports pre-existing research notebook dependency and typing issues. Scoped runtime checks pass. No unrelated notebook changes were made.

Live mode updates metadata and release observations, not the complete 11-feature model row. New repositories require definition-compatible feature JSON for prediction. The collector remains unfinished.

The diagnostic audit found forks_checked=100 for all 142 good-label rows, compared with 52 of 98 uncertain-label rows. This is a collection-bias warning, not proof of leakage or a corrected model. A controlled ablation, independent evaluation set, and calibration review remain necessary before claiming general-purpose trust ranking.

Release age is present in 179 of 240 rows. Of 61 missing ages, 58 rows report zero releases and three report positive counts. The CSV alone cannot establish whether collection was exhaustive. Existing median imputation is preserved and live release evidence remains separate.
