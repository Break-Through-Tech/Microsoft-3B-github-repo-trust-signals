# Model input review

The baseline is the latest TUI supplied at C:\Users\warpe\Downloads\team-assessment-cli-and-website. Its Python modules and model artifact were compared byte-for-byte with the working local package. The model hash is unchanged. The adapted TUI preserves its six tabs, bordered frame, whitespace, key navigation, paging, and responsive wrapping, adding repository entry and R to assess another repository.

Potentially score-inflating features require a separate evaluated model change. This implementation deliberately preserves the reviewed logistic regression weights and preprocessing while making their limitations visible. To inspect risks without fitting a model:

    uv run python tools/audit_model_inputs.py

forks_checked measures collection effort or sampling depth and should be tested for removal. A missing release age may mean no releases or unavailable retrieval. The existing evaluated model still imputes that field to its training median; the report now exposes both the missing input and its release-evidence state.

The earlier notebook constructed labels from contributor and release thresholds. That target-construction issue was addressed by the supplied label-agreement artifact before this refactor. This does not establish that remaining label selection, correlated features, train/holdout similarity, or collection effects are resolved. Extreme probabilities alone neither establish leakage nor validate calibration.

The next ablation should keep identical evaluation repositories, remove collection-effort fields, fit preprocessing only on training folds, and test release-state features with compatible collection coverage. Report changed predictions and calibration alongside AUC. Do not select a production replacement based only on the best random-split score.
