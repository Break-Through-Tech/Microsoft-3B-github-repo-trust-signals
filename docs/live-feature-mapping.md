# Live feature mapping for zara-label-agreement-v1

The selected training/train_assessment.py takes numeric columns directly from repo_featuresFINAL.csv in CSV order. It contains no raw GitHub collector. The separate evaluation notebook includes models with different targets and preprocessing. Its experiments cannot define this model's extraction contract.

Darren's darren/shared-pipeline-cli branch contains consolidation.py, temporal.py, consolidation and temporal tests, and assessment.py. The pipeline normalizes IDs, checks duplicate keys, merges saved exports, retains missing measurements separately from zero, and produces validation outputs. The assessment accepts a row and delegates prediction to a supplied adapter. Its missing-adapter path is explicit. That branch does not supply the selected trained estimator or an eleven-input live extractor. The current shared function uses the separately bundled selected estimator parameters.

Each training definition below is the corresponding numeric export column. Upstream collection choices missing from the export are marked unresolved. The fitted pipeline replaces null with the listed training median, scales with the saved mean and scale, then applies logistic regression. Observed zero is retained.

| Exact column | Measurement and live mapping | Missing implementation or unresolved definition | Median |
|---|---|---|---:|
| days_since_last_commit | Exported commit age | Commit selection, timestamp and rounding | 3 |
| release_count | Exported release count | Draft/prerelease policy and pagination | 49 |
| days_since_last_release | Exported release age. fetch_metadata records a separate public release observation | Training release selection and rounding | 20 |
| contributor_count | Exported contributor count | Anonymous contributors, pagination and limits | 277.5 |
| stars_to_forks | Exported ratio | Denominator policy, zero forks and rounding | 6.6 |
| forks_checked | Exported fork sample size | Ordering, cap, inclusion rules | 100 |
| active_fork_ratio | Exported fraction active in sampled forks | Activity criterion, observation window and denominator | 0 |
| merged_pr_count | Exported merged PR count | Search scope, completeness and truncation | 1069 |
| archived | Binary archive flag. fetch_metadata reads repository archived | Direct flag | 0 |
| has_license | Binary license presence. Live proxy uses non-null GitHub license object | Original classifier for unrecognized licenses unverified | 1 |
| repo_age_days | Numeric age in days. Live proxy uses elapsed whole days from created_at | Original reference time and rounding unverified | 3247 |

Unseen live rows currently use up to three metadata fields with the other fields explicitly missing. The response status is partial. The training evaluation does not validate this missingness pattern. Full extraction requires the upstream collector or equivalent definition evidence. No new classifier was trained.
