# Assessment contract

gh_signals.assessment.assess_repository(repo, saved=False, token=None, feature_document=None) is the shared entry point. CLI and TUI call it directly. The website posts to /api/assessment, which calls the same function. JavaScript renders the returned report.

The bundled logistic regression artifact is src/gh_signals/resources/assessment_model.json. Its SHA-256 is b41b704b203619472061d569e88b9769fc8ca10e030ffa8b91c9565e46be9222. Weights, intercept, training medians, scaling, threshold, and train/holdout assignments are preserved. No retraining was performed.

The score reflects similarity to our known-good examples and does not guarantee safety. It estimates agreement with the team's good/uncertain labels. Saved-row predictions are checked unchanged for all 240 rows. Sparse temporal pilots and documented relationships support interpretation but remain outside the 11 fitted inputs.

## New measurements

gh_signals.model.predict_features(features, source="collection run") accepts exactly the 11 names in the model artifact, with null/None for unobserved inputs. All-unobserved rows remain unavailable. Validation rejects nonfinite, negative, extra, or invalid binary measurements.

CLI feature files have repo, source, and features keys. The CLI checks repository identity. The shared endpoint accepts this object as feature_document. Automatic definition-compatible collection of all 11 inputs remains pending. Live mode refreshes identity, public release-state evidence, and README commit dates only.

## JSON schema version 1.0

Successful --json output is one JSON object without banners. Runtime errors produce a JSON error object on stdout and a diagnostic on stderr. Syntax errors use argparse's stderr output and exit 2.

- schema_version is "1.0".
- repo and identity provide the normalized name, observed GitHub ID, and repository URL.
- status is complete when the model is available or partial when unavailable.
- mode distinguishes saved from live_metadata.
- assessment contains kind=logistic_regression, version, meaning, score or unavailable reason, inputs, missing inputs, imputed values, log-odds contributions, dataset role, metrics, and limitations.
- heuristic_score is null. This implementation introduces no separate heuristic.
- metadata holds the live GitHub record or an empty object in saved mode.
- provenance records fork/template classification or saved-only/no-recorded-parent state.
- research, observations, and relationships retain historical measurements, coverage, source links, and labeled edges.
- evidence_sources cites evidence about the assessed repository.
- sources selects relevant study references. methodology contains the full curated registry. Study references do not establish facts about a new repository.
- release_data distinguishes model-row release state, optional live observation, and preserved preprocessing.
- generated_at, metadata_observed_at, and api_calls describe this lookup. CSV feature collection times remain unavailable.
- next_commands gives commands to inspect more detail.

A low model score is a successful assessment. Exit 0 means completed assessment/detail. Exit 3 means partial/unscored assessment with useful evidence. Exit 1 indicates input/resource/network execution failure. Exit 2 indicates command syntax or absent repository in a noninteractive environment. Exit 4 indicates GitHub returned 404, which can also mean private or inaccessible.

## Release dates

The final CSV has 179/240 populated release ages, or 74.5833%. Of the 61 missing ages, 58 also report zero releases. Three report positive counts but no age. Run the audit for exact identities:

    uv run python tools/audit_release_data.py

Zero saved release counts support a recorded no-release state with an exhaustive-collection caveat. Positive counts with missing ages remain unavailable. Observed ages are measured, with collection-time limitations.

Live public-release lookup independently returns no_published_releases, measured, or unavailable. It never changes the historical model inputs. A missing release age still receives the original training median.

## Inspected upstream work

This branch starts from team main 9180d7536f501db15b342b16705692a667ef126b. The website came from Elizabeth's original-repo-detector commit 582474c, preserving its design, charts, and graph layout. The local integrated package supplied the evaluated model, historical observations, and TUI behaviors.

Darren's 988411fee2305a3fb695fd768cd44196ea0bc5d6 adapter contract and Elizabeth's contributor branch were inspected and cited. No teammate branch was merged wholesale. Unselected contributor fields remain research references.
