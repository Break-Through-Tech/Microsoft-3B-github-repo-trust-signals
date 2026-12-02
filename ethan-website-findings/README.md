# Ethan’s repository activity and temporal findings

I investigated how repository activity, popularity and project relationships can help people evaluate unfamiliar GitHub repositories. I tested misleading shortcuts, made measurement coverage explicit, and brought the evidence into a local implementation built on Elizabeth’s repository detector.

## Use this folder

Browse the ranked findings below. Copy images from `assets/` and use [`data/findings.json`](data/findings.json) for website implementation. Local paths in the JSON are relative to this folder root. Upload this extracted folder to GitHub so its images, notebook and code links are browsable.

## What to keep

- Small section: ranks 1–3.
- Standard section: ranks 1–5.
- Expanded research section: add ranks 6–9.
- Product demo: ranks 10–11.
- Historical background: ranks 12–16.

Ranks reflect clarity, distinctiveness, evidence and overlap, not a ranking of scientific certainty.

| Rank | Finding | Priority | Source |
|---|---|---|---|
| 1 | [Quiet repositories can still have documented downstream use](#finding-1) | Must keep | M3, slide 4 |
| 2 | [Counterexamples exposed the limits of repository age](#finding-2) | Must keep | M2, slide 4 |
| 3 | [Development after viral attention varied by project](#finding-3) | Must keep | M2, slide 6 |
| 4 | [The export preserves unknown counts as unknown](#finding-4) | Must keep | M4, slide 5 |
| 5 | [Documented alternatives and recorded forks are different relationships](#finding-5) | Must keep | M3, slide 7 |
| 6 | [Daily timing conclusions depend on day boundaries](#finding-6) | Keep if space allows | M3, slide 5 |
| 7 | [Several popularity metrics repeat the same information](#finding-7) | Keep if space allows | M1, slide 8 |
| 8 | [The original labels were strongly imbalanced by age](#finding-8) | Keep if space allows | M1, slide 5 |
| 9 | [Signals behaved differently across repository age groups](#finding-9) | Keep if space allows | M2, slide 5 |
| 10 | [The CLI connects a finding to inspectable source evidence](#finding-10) | Keep if space allows | M4, slide 4 |
| 11 | [The CLI presents a short finding and its limits together](#finding-11) | Appendix | M4, slide 6 |
| 12 | [Removing Microsoft repositories did not erase the observed separation](#finding-12) | Appendix | M1, slide 7 |
| 13 | [Age stratification changed which signals looked useful](#finding-13) | Appendix | M1, slide 6 |
| 14 | [The baseline ranked candidate repository signals](#finding-14) | Appendix | M1, slide 4 |
| 15 | [REA showed a simultaneous weekly attention and commit surge](#finding-15) | Appendix | M2, slide 7 |
| 16 | [The prototype organized evidence for newcomers](#finding-16) | Appendix | M3, slide 6 |

## Source boundaries

Code links are pinned to the two inspected branch commits. The paged CLI source is nested inside its committed ZIP and wheel; internal paths below are extraction locations, not standalone GitHub files. That branch predates the latest tabbed interface. The original M1 notebook is included as an upload with no verified GitHub source path. Some exact slide plotting routines remain unavailable.

The notebook and collectors were not run. Full frozen histories, collection caches and all historical inputs are not included. Saved observations describe their historical windows, not current repository status.

<a id="finding-1"></a>

## 1. Quiet repositories can still have documented downstream use

**Must keep | Milestone 3, slide 4**

h11 and Rich had zero verified non-merge commits in the saved 90-day window, while other projects declared them as runtime dependencies.

![Quiet repositories can still have documented downstream use. h11 and Rich had zero verified non-merge commits in the saved 90-day window, while other projects declared them as runtime dependencies.](assets/activity-screen.png)

![Quiet repositories can still have documented downstream use. h11 and Rich had zero verified non-merge commits in the saved 90-day window, while other projects declared them as runtime dependencies.](assets/downstream-use.png)

The six-candidate screen used a provisional limit of five non-merge commits. h11 and Rich passed with verified zeros. Ripgrep, regex, Flask and ML-For-Beginners already exceeded that limit with observed minima of 24, 7, 16 and 16. HTTPcore and Uvicorn declared h11; Typer declared Rich. This challenges the assumption that useful software must receive frequent commits.

**Interpretation limit:** These are six selected cases. Zero measured non-merge commits does not mean zero development of every kind, abandonment, security, or current support. The 90-day UTC window is [2026-07-16T03:14:56.854050Z, 2026-10-14T03:14:56.854050Z).

**Why keep:** The clearest counterexample to a simplistic activity score.

**Code and evidence:**

- [research_milestone1/screening.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/screening.py#L13): Coverage-aware exact and lower-bound counts; `count_cached_commits`.
- [research_milestone1/build_findings.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/build_findings.py#L22): Verifies saved histories and creates activity/adoption figures; `main`.
- [research_milestone1/figures/activity_screen.png](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/figures/activity_screen.png): Saved screening chart.
- [research_milestone1/figures/downstream_use.png](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/figures/downstream_use.png): Saved dependency chart.
- [research_milestone1/test_screening.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/test_screening.py): Boundary, duplicate and missing-versus-zero checks.

**Source status:** Frozen-history and adoption caches are omitted from this GitHub export; review the method without claiming the checkout alone reproduces the observation.

<a id="finding-2"></a>

## 2. Counterexamples exposed the limits of repository age

**Must keep | Milestone 2, slide 4**

Age separation fell from AUC 0.976 to 0.708 after 30 older maintenance counterexamples were added.

![Counterexamples exposed the limits of repository age. Age separation fell from AUC 0.976 to 0.708 after 30 older maintenance counterexamples were added.](assets/m2-s4-counterexamples-exposed-the-limits-of-repository-age-1.png)

At a fixed reference time, the original 106 repositories had age AUC 0.972. Adding 30 known-good repositories produced 136 repositories and age AUC 0.976. Adding 30 older maintenance counterexamples produced 166 and reduced age AUC to 0.708. Direction-independent push-recency AUC on the last cohort was 0.925. The strongest result is the stress test: a promising signal weakened under harder comparisons.

**Interpretation limit:** These overlapping cohorts are not independent test sets. Maintenance counterexamples were deliberately activity-selected. The 0.925 comes from this slide image; do not substitute 0.931 from another slide/version. Recent pushes are not a universal maintenance or trust verdict.

**Why keep:** Shows research judgment and tests a misleading shortcut.

**Code and evidence:**

- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Builds original_106, expanded_good_136 and full_166 cohort comparisons; cell 10 (ID `5f4051d8`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): evaluate_signals computes raw and direction-independent AUC; cell 8 (ID `2381e57f`).

**Source status:** Notebook outputs are cleared. The historical snapshot must be supplied. The archived CLI finding states recency AUC 0.931, while slide M2 S4 states 0.925; the code definition alone does not resolve that version discrepancy.

<a id="finding-3"></a>

## 3. Development after viral attention varied by project

**Must keep | Milestone 2, slide 6**

OpenClaw had commits in all eight observed follow-up weeks; DeepSeek-R1 had commits in four.

![Development after viral attention varied by project. OpenClaw had commits in all eight observed follow-up weeks; DeepSeek-R1 had commits in four.](assets/standardized-pilot-comparison.png)

The original slide pairs weekly star gains with commit activity. The later standardized recount uses default-branch reachable non-merge commits, UTC committer dates and Sunday-start weeks. Its saved post-period median weekly counts are 1841.5 for OpenClaw and 1.5 for DeepSeek-R1. Show persistence within each project rather than ranking projects by raw commit volume.

**Interpretation limit:** DeepSeek-R1 lacks a complete pre-peak baseline. Repository purpose and scale differ; panel scales differ. Stars measure attention and commit counts do not establish code quality, trust or causation. Later frozen-head recounts do not reconstruct historical branch state.

**Why keep:** An accessible visual explanation of why popularity alone is insufficient.

**Code and evidence:**

- [research_milestone1/standardize_pilots.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/standardize_pilots.py#L40): Creation- and cutoff-aware weekly recount; `weekly_row`.
- [research_milestone1/standardize_pilots.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/standardize_pilots.py#L253): Standardized comparison charts; `charts`.
- [research_milestone1/figures/standardized_pilot_comparison.png](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/figures/standardized_pilot_comparison.png): Saved common-method comparison.
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Original paired attention and commit plots; cell 22 (ID `dGUe9HET72BN`).
- [research_milestone1/test_pilot_methods.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/test_pilot_methods.py): Coverage and pilot-method checks.

**Source status:** Historical notebook plots and the subsequent standardized recount are distinct versions; the complete histories and pilot input tables are not bundled in this checkout.

<a id="finding-4"></a>

## 4. The export preserves unknown counts as unknown

**Must keep | Milestone 4, slide 5**

For Ripgrep, the CLI records an observed minimum of 24 commits while keeping the exact count null.

![The export preserves unknown counts as unknown. For Ripgrep, the CLI records an observed minimum of 24 commits while keeping the exact count null.](assets/m4-s5-the-export-preserves-unknown-counts-as-unknown-1.png)

The screenshot shows activity_lower_bound: 24 and a measurement whose value is null, alongside coverage_status and the observation cutoff. h11’s verified zero and Ripgrep’s unknown exact count remain distinct. This preserves useful evidence without turning incomplete history into a fabricated count.

**Interpretation limit:** This is an older saved CLI screenshot. The CSV records coverage; it does not itself contain Ripgrep’s 24 lower bound, which is supported by the slide and activity figure. The example explains a representation, not a live API response.

**Why keep:** A concrete engineering contribution that makes the evidence usable.

**Code and evidence:**

- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Parses blank saved metric values as None; retains lower bound; `lookup`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research.py`, then see line 34.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Serializes the Detection dataclass including research; `Detection.to_dict`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/detect.py`, then see line 36.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Prints structured JSON via result.to_dict(); `main`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/cli.py`, then see line 62.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Stores Ripgrep blank exact value and lower bound 24; `activity and screen records`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research_data.json`, then see line 1391.
- [research_milestone1/screening.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/screening.py#L13): Core exact versus lower-bound measurement contract; `count_cached_commits`.

**Source status:** CLI files are inside the ZIP and wheel, not standalone GitHub paths. Download/extract or use the verified source copies in code_reference/cli/.

<a id="finding-5"></a>

## 5. Documented alternatives and recorded forks are different relationships

**Must keep | Milestone 3, slide 7**

The provenance map distinguishes three documented OpenClaw relationships from one GitHub-recorded fork.

![Documented alternatives and recorded forks are different relationships. The provenance map distinguishes three documented OpenClaw relationships from one GitHub-recorded fork.](assets/provenance-map.png)

OpenClaw is the reference project. Reviewed documentation describes HKUDS/nanobot as inspired by OpenClaw, NanoClaw as an alternative, and ZeroClaw through comparison. GitHub records Maxmount/hkuds-nanobot as a fork of HKUDS/nanobot. Dashed edges denote documented relationships; the solid edge denotes recorded fork metadata.

**Interpretation limit:** Documentation does not prove code inheritance, originality, independent implementation or quality. A false fork flag alone does not prove original authorship. Pinned README and metadata artifacts are not bundled in the small source ZIP.

**Why keep:** Explains the tool’s relationship context and avoids treating all related projects as clones.

**Code and evidence:**

- [research_milestone1/build_clone_findings.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/build_clone_findings.py#L15): Separates recorded forks from documented alternatives; `provenance_kind`.
- [research_milestone1/build_clone_findings.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/build_clone_findings.py#L25): Reviews five-project provenance and builds chart; `main`.
- [research_milestone1/figures/provenance_map.png](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/figures/provenance_map.png): Saved provenance map.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Packaged reviewed provenance records; `provenance`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research_data.json`, then see line 2.
- [research_milestone1/test_clone_provenance.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/test_clone_provenance.py): Provenance classification checks.

**Source status:** The chart and method are available; the full pinned README/raw provenance evidence remains in the larger handoff.

<a id="finding-6"></a>

## 6. Daily timing conclusions depend on day boundaries

**Keep if space allows | Milestone 3, slide 5**

Re-binning the same REA commits into UTC−12, UTC and UTC+14 changes the daily curve.

![Daily timing conclusions depend on day boundaries. Re-binning the same REA commits into UTC−12, UTC and UTC+14 changes the daily curve.](assets/m3-s5-daily-timing-conclusions-depend-on-day-boundaries-1.png)

Branch history, timestamps and merge policy stay fixed while hypothetical calendar boundaries change. This sensitivity check shows why an apparent daily lead or lag between attention and development needs aligned, verified time bins.

**Interpretation limit:** These zones are illustrative scenarios, not verified star-history API boundaries or an uncertainty interval. No estimated star-to-commit lag or causal ordering is established.

**Why keep:** A distinctive methodological finding with a direct visual demonstration.

**Code and evidence:**

- [research_milestone1/analyze_rea_daily.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/analyze_rea_daily.py#L40): Rebins non-merge commits using hypothetical timezone offsets; `utc_counts`.
- [research_milestone1/analyze_rea_daily.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/analyze_rea_daily.py#L157): Builds native-bin and sensitivity charts; `charts`.
- [research_milestone1/figures/rea_boundary_sensitivity.png](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/figures/rea_boundary_sensitivity.png): Saved sensitivity chart.
- [research_milestone1/test_rea_alignment.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/test_rea_alignment.py): Source-week validation and timezone boundary checks.

**Source status:** This tests assumptions rather than establishing the star source timezone or a causal lag.

<a id="finding-7"></a>

## 7. Several popularity metrics repeat the same information

**Keep if space allows | Milestone 1, slide 8**

Fork count and network count had a displayed correlation of 1.00; other popularity counts were also strongly correlated.

![Several popularity metrics repeat the same information. Fork count and network count had a displayed correlation of 1.00; other popularity counts were also strongly correlated.](assets/m1-s8-several-popularity-metrics-repeat-the-same-information-1.png)

The heatmap reports pairwise correlations among stars, forks, subscribers and network size. Off-diagonal values among the other popularity counts are about 0.75–0.81. Treating each as an independent endorsement can overstate how much distinct evidence is available.

**Interpretation limit:** A displayed correlation of 1.00 is rounded and sample-specific. Correlation does not automatically determine which inputs a model should remove.

**Why keep:** Compact explanation of feature redundancy.

**Code and evidence:**

- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Original numeric-signal correlation heatmap; cell 36 (ID `cdaa32ed`).
- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Defines numeric_signals including popularity columns; cell 34 (ID `de50884b`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): popularity_columns, popularity_corr and correlation heatmap; cell 14 (ID `77560094`).

**Source status:** The original notebook computes a full numeric-signal correlation matrix on the 106-repository metadata. The slide displays a four-feature subset; its dedicated subset-rendering code is not in this upload.

<a id="finding-8"></a>

## 8. The original labels were strongly imbalanced by age

**Keep if space allows | Milestone 1, slide 5**

The original sample had 48 good repositories and no uncertain repositories in the 10+ year age group.

![The original labels were strongly imbalanced by age. The original sample had 48 good repositories and no uncertain repositories in the 10+ year age group.](assets/m1-s5-the-original-labels-were-strongly-imbalanced-by-age-1.png)

The 106-repository age distribution was: under 2 years, 4 good and 18 uncertain; 2–5 years, 8 good and 5 uncertain; 5–10 years, 22 good and 1 uncertain; 10+ years, 48 good and 0 uncertain. This helps explain why age looked so strong in the first baseline.

**Interpretation limit:** This is the original cohort, not the later 166- or 240-repository dataset. No within-group AUC can be estimated where one class is absent.

**Why keep:** Provides the visual explanation behind the counterexample stress test.

**Code and evidence:**

- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Original 106-repository age measurements; cell 33 (ID `YYCyAqLXnG1y`).
- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Saved original label counts; cell 30 (ID `b08a65a6`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): pd.cut age groups and class-count crosstab; cell 12 (ID `93c44422`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): original_106 cohort filter is defined here; cell 10 (ID `5f4051d8`).

**Source status:** The uploaded notebook supplies original age/label context but no age-group crosstab or pd.cut code. The later notebook remains a related method reference rather than an exact original slide reproduction.

<a id="finding-9"></a>

## 9. Signals behaved differently across repository age groups

**Keep if space allows | Milestone 2, slide 5**

In the expanded sample, recent pushes and open issue counts separated the 2–5 year groups more clearly than stars or forks.

![Signals behaved differently across repository age groups. In the expanded sample, recent pushes and open issue counts separated the 2–5 year groups more clearly than stars or forks.](assets/m2-s5-signals-behaved-differently-across-repository-age-groups-1.png)

The expanded-cohort heatmap shows raw AUC. For 2–5 years, days_since_push is 0.19, equivalent to direction-independent separation 0.81; open issues is 0.79 and stars/forks are about 0.62. Values below 0.5 may indicate useful separation in the reverse direction.

**Interpretation limit:** The Milestone 1 heatmap uses direction-independent AUC, while this heatmap uses raw AUC. Do not compare their colors directly. Age buckets still contain selection effects and small samples. Open issue counts do not establish issue quality or responsiveness.

**Why keep:** Adds context when the website has room for deeper signal analysis.

**Code and evidence:**

- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Age-stratified signal evaluation and raw_auc heatmap; cell 12 (ID `93c44422`).

**Source status:** This code explicitly pivots raw_auc. Do not reinterpret its color scale as direction-independent AUC. Historical inputs are required.

<a id="finding-10"></a>

## 10. The CLI connects a finding to inspectable source evidence

**Keep if space allows | Milestone 4, slide 4**

The h11 assessment links its zero-commit measurement to HTTPcore and Uvicorn dependency evidence.

![The CLI connects a finding to inspectable source evidence. The h11 assessment links its zero-commit measurement to HTTPcore and Uvicorn dependency evidence.](assets/m4-s4-the-cli-connects-a-finding-to-inspectable-source-evidence-1.png)

![The CLI connects a finding to inspectable source evidence. The h11 assessment links its zero-commit measurement to HTTPcore and Uvicorn dependency evidence.](assets/m4-s4-the-cli-connects-a-finding-to-inspectable-source-evidence-2.png)

The two screenshots show the assessment and a pinned HTTPcore manifest page. The research moves from a chart into a tool a newcomer can inspect. The pinned dependency manifests supplied through the research note are listed in sources/source_register.json.

**Interpretation limit:** Screenshots document an earlier local implementation and may differ from the current tabbed CLI. Dependency declarations establish use relationships, not deployment volume or a safety guarantee.

**Why keep:** Useful product proof, but overlaps the top-ranked research finding.

**Code and evidence:**

- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Builds summary and selects downstream evidence; `_summarize`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research.py`, then see line 13.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Matches measurements by numeric GitHub identity; `lookup`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research.py`, then see line 34.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Prints source URLs and measurement coverage; `_print_research`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/cli.py`, then see line 17.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Packaged reviewed dependency evidence; `adoption`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research_data.json`, then see line 1481.
- [demos/paged-cli/README.md](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/README.md): Demo usage and installation boundaries.

**Source status:** The reviewed ZIP is the older paged CLI, not the latest tabbed local version. It combines live metadata with packaged historical research.

<a id="finding-11"></a>

## 11. The CLI presents a short finding and its limits together

**Appendix | Milestone 4, slide 6**

The OpenClaw finding summarizes the eight-versus-four active-week comparison and states its coverage limits.

![The CLI presents a short finding and its limits together. The OpenClaw finding summarizes the eight-versus-four active-week comparison and states its coverage limits.](assets/m4-s6-the-cli-presents-a-short-finding-and-its-limits-together-1.png)

This screenshot demonstrates turning temporal measurements into a concise explanation. A newcomer can read a finding, investigate its evidence and retain the same measurement context in the export.

**Interpretation limit:** This is a screenshot of a saved tool output, not independent new research. Do not claim the historical statement is a live repository status.

**Why keep:** Completes the research-to-tool narrative; use with the demo.

**Code and evidence:**

- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): OpenClaw and DeepSeek finding and limit strings; `viral pilot finding`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/milestone_findings.json`, then see line 10.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Selects repository-related saved findings; `lookup`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research.py`, then see line 34.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Prints each finding and its limit; `_print_research`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/cli.py`, then see line 17.

**Source status:** These are authored saved findings surfaced by code; they are not dynamically inferred causal conclusions.

<a id="finding-12"></a>

## 12. Removing Microsoft repositories did not erase the observed separation

**Appendix | Milestone 1, slide 7**

The original comparison retained strong signal separation after Microsoft-owned repositories were removed.

![Removing Microsoft repositories did not erase the observed separation. The original comparison retained strong signal separation after Microsoft-owned repositories were removed.](assets/m1-s7-removing-microsoft-repositories-did-not-erase-the-observed-separation-1.png)

The before/after bar chart checks whether the initial patterns were driven solely by Microsoft repositories. Several signals remained strong. This was a useful robustness check on one source of owner concentration.

**Interpretation limit:** This does not remove all organization, ecosystem or dataset-selection bias. The supplied image is cropped at the bottom, so some labels/legend are unavailable. Preserve it as a historical exhibit or rebuild from source code before prominent publication.

**Why keep:** A useful check, but the counterexample test is more informative.

**Code and evidence:**

- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Original owner counts, including 23 Microsoft good repositories; cell 6 (ID `nL1F9rOGgaC5`).
- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Original owner-composition interpretation; cell 8 (ID `xjQLUc7HgaC7`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): owners.ne("microsoft") and before/after signal comparison; cell 14 (ID `77560094`).

**Source status:** The uploaded notebook preserves the owner concentration finding but does not contain a without-Microsoft evaluation or side-by-side bar-chart implementation. The later notebook remains the related code reference.

<a id="finding-13"></a>

## 13. Age stratification changed which signals looked useful

**Appendix | Milestone 1, slide 6**

Push recency retained separation within age groups, but the strength depended on the group.

![Age stratification changed which signals looked useful. Push recency retained separation within age groups, but the strength depended on the group.](assets/m1-s6-age-stratification-changed-which-signals-looked-useful-1.png)

This original-cohort heatmap uses direction-independent AUC. It displays push-recency separation around 0.68 for 2–5 years, 1.00 for 5–10 years and 0.74 for under 2 years. Breaking the sample into age groups reduces one obvious imbalance while exposing limited group sizes.

**Interpretation limit:** The 5–10 year group had only one uncertain repository, making the 1.00 especially unstable. Stratification does not eliminate confounding. This is an earlier cohort than Milestone 2 slide 5.

**Why keep:** Historical support for the more complete age-analysis story.

**Code and evidence:**

- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Original single-signal direction-independent AUC definition; cell 38 (ID `693efa6f`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Age grouping and within-group evaluation; cell 12 (ID `93c44422`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Defines separation_auc = max(raw_auc, 1 - raw_auc); cell 8 (ID `2381e57f`).

**Source status:** Original notebook confirms max(AUC, 1-AUC) as the separation metric. It contains no within-age-group evaluation or stratified heatmap implementation; the later notebook is still the related method reference.

<a id="finding-14"></a>

## 14. The baseline ranked candidate repository signals

**Appendix | Milestone 1, slide 4**

Age, issue counts, subscribers and push recency separated the original labeled groups more strongly than several other metadata signals.

![The baseline ranked candidate repository signals. Age, issue counts, subscribers and push recency separated the original labeled groups more strongly than several other metadata signals.](assets/m1-s4-the-baseline-ranked-candidate-repository-signals-1.png)

The original baseline is an exploratory single-signal, direction-independent AUC ranking. The dashed 0.5 line marks chance-level separation. Later age-stratified checks and counterexamples tested whether the ranking reflected sample construction.

**Interpretation limit:** Exploratory separation is not held-out model accuracy, a calibrated probability of trust or causal evidence. Use alongside the later stress test rather than as the headline result.

**Why keep:** Background for readers interested in the research progression.

**Code and evidence:**

- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Original 106-repository per-signal AUC code and saved ranking; cell 38 (ID `693efa6f`).
- [references/milestone-1-original.ipynb](references/milestone-1-original.ipynb): Fractional-day age and push-recency definitions; cell 33 (ID `YYCyAqLXnG1y`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): evaluate_signals and single-signal bar plot; cell 8 (ID `2381e57f`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Original cohort filter; cell 10 (ID `5f4051d8`).

**Source status:** The uploaded original notebook includes the 106-repository AUC method and saved table, including age AUC 0.971545. It does not contain the exact slide bar-chart rendering. Saved push-recency AUC is 0.884146; do not silently equate every value with a later slide or snapshot.

<a id="finding-15"></a>

## 15. REA showed a simultaneous weekly attention and commit surge

**Appendix | Milestone 2, slide 7**

The original slide reported 78,520 stars and 1,064 counted commits in one completed week.

![REA showed a simultaneous weekly attention and commit surge. The original slide reported 78,520 stars and 1,064 counted commits in one completed week.](assets/m2-s7-rea-showed-a-simultaneous-weekly-attention-and-commit-surge-1.png)

The historical weekly chart motivates looking at attention and development together. The final displayed week is a separate later interval and must not be assumed to be a complete follow-up window. The later standardized recount records 1,165 peak-week non-merge commits for REA.

**Interpretation limit:** 1,064 from this slide and 1,165 from the later recount belong to different measurement versions. Do not silently replace or combine them. The chart alone does not establish meaningful work, sustained follow-up development, trust, or whether attention preceded development.

**Why keep:** Interesting case study, but its historical method needs more explanation than the standardized comparison.

**Code and evidence:**

- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Reads weekly commit API response; cell 26 (ID `bChdyso0iOnt`).
- [notebooks/002_temporal_research.ipynb](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/notebooks/002_temporal_research.ipynb): Plots completed and unfinished REA weeks; cell 27 (ID `IKM1C5n8iamZ`).
- [research_milestone1/standardize_pilots.py](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/d6ecf8b22a80d705f322e9044dcc3fd620e6ce0b/research_milestone1/standardize_pilots.py#L72): Later common-method recount with different historical interpretation; `main`.

**Source status:** Notebook output is cleared and original REA inputs are absent. The earlier 1,064 and later 1,165 counts must remain versioned. Live collection cells were not run.

<a id="finding-16"></a>

## 16. The prototype organized evidence for newcomers

**Appendix | Milestone 3, slide 6**

The proposed flow takes an unfamiliar repository through relationship context, supporting evidence and review needs.

![The prototype organized evidence for newcomers. The proposed flow takes an unfamiliar repository through relationship context, supporting evidence and review needs.](assets/m3-s6-the-prototype-organized-evidence-for-newcomers-1.png)

The diagram connects the research to a user task: identify relationships; show activity, documented use, sources and dates; distinguish verified facts, unverified claims and missing evidence. It is useful as product rationale.

**Interpretation limit:** This slide describes a prototype goal, not a separately validated research finding or a guarantee that every feature is deployed.

**Why keep:** Keep for a methodology or product section rather than a findings grid.

**Code and evidence:**

- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Connects live metadata and packaged research; `_from_record`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/detect.py`, then see line 94.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Assembles summary, measurements, provenance, sources and findings; `lookup`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/research.py`, then see line 34.
- [demos/paged-cli/original-repo-detector-python-demo-paged.zip](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/blob/1bc3287efcd8e9d92f44c1106fa8bb52210452ef/demos/paged-cli/original-repo-detector-python-demo-paged.zip): Renders activity, sources and findings sections; `_print_research`; extract `original_repo_detector-1.0.0-py3-none-any.whl!/original_repo_detector/cli.py`, then see line 17.

**Source status:** The slide is a product flow, not a chart generated by one function. These files implement related behavior; no deployed website connection was verified.

## Supporting files

- [`data/findings.json`](data/findings.json): ranked website copy, asset paths, source references and limitations.
- [`data/temporal-features-long.csv`](data/temporal-features-long.csv): 93 historical measurement records.
- [`data/feature-dictionary.csv`](data/feature-dictionary.csv): 30 candidate definitions.
- [`data/model-evaluation.json`](data/model-evaluation.json): optional saved experimental model evaluation; separate from the temporal pilots.
- [`references/milestone-1-original.ipynb`](references/milestone-1-original.ipynb): unchanged original notebook.
- [`references/slide-index.json`](references/slide-index.json): exact selected slide text, notes and original asset mapping.
- [`references/source-register.json`](references/source-register.json): sources, reviewed commits and evidence boundaries.
- [`references/asset-manifest.json`](references/asset-manifest.json): asset provenance and hashes.

The optional model records 46/48 holdout label matches and ROC AUC 0.9768 on one saved split. These measure agreement with supplied labels, not verified trustworthiness; its 11 inputs are separate from the sparse temporal pilot features.

Cell positions in notebook references are one-based, not execution counts. Cell 45 of the original notebook contains author notes summarizing David’s guidance, not a verbatim transcript. The notebook recomputes time-based features and contains live collection and Drive operations. Inspect those before running it.

All 23 supplied/extracted image assets are retained. The M2 slide 3 divider is decorative and excluded from ranked findings. Duplicate source images remain available for slide traceability; preferred images identify what to publish.