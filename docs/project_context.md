# SAT Project Context

## Project
Explainable AI-Based Satellite Telemetry Anomaly Detection and Spacecraft Health Monitoring

## Current Research Question
Can classical ML and temporal deep-learning models detect anomalous behaviour
in real spacecraft telemetry, while producing interpretable channel-level
evidence for the detected anomaly?

---

## Overall Project Status

Project start: 8 October 2026

Core target: 31 October 2026

Progress reviewed through: Sunday 11 October 2026 - reproducible data pipeline and revision/buffer

Completed through: Sunday pipeline implementation and demo execution; revision topics reviewed

Pending: Learner Explain-It Check response; resolve the source-paper discrepancy in its stated total training count

Next planned task: Monday 12 October - Define baseline and evaluation, after the pending checks above.

## Completed Milestones

### Day 1 — 8 October 2026
- Project plan reviewed.
- Research objective established.
- One-page project map completed.
- Official RESPOND 2024 material reviewed.
- OPSSAT-AD 2025 paper reviewed.
- GitHub repository created.
- Repository structure created.
- OPSSAT-AD v2 downloaded and verified.
- Data Card completed.
- Decision Log completed.
- Python 3.12 environment configured.
- Jupyter kernel configured.
- Initial dataset inspection notebook created and run successfully.
- Day 1 documentation committed and pushed to GitHub.

### Day 2 — Dataset Anatomy
- Task 0: workspace/environment verification completed.
- Existing notebook confirmed:
  notebooks/01_dataset_inspection.ipynb
- Python 3.12 project environment confirmed.
- OPSSAT-AD source files confirmed available locally.
- No raw dataset files modified.
- Task 1: documented what dataset.csv and segments.csv represent.
- Task 2: identified label/anomaly-related fields, train/test indicator,
  fragment identifiers, channel identifiers, raw telemetry fields and
  handcrafted feature fields.
- Unconfirmed label encodings, sampling semantics and telemetry units remain
  marked ⚠️ Needs verification.

---

## Primary Dataset

OPSSAT-AD

Source:
https://zenodo.org/records/15108715

Primary research paper:
Ruszczak et al. (2025),
"The OPS-SAT benchmark for detecting anomalies in satellite telemetry."

Dataset characteristics already verified:
- dataset.csv: 2,123 rows × 23 columns
- segments.csv: 303,493 rows × 8 columns
- 9 source telemetry channels
- published train/test split
- raw telemetry representation plus handcrafted-feature representation

---

## Core Models

1. Statistical / threshold-based baseline
2. Isolation Forest
3. LSTM Autoencoder

These are parallel approaches.

Transformer-based approaches remain optional and must not delay the core system.

---

## Explainability Scope

The project aims to provide channel/signal-level evidence for detected anomalies.

This does NOT mean:
- proving physical spacecraft root cause
- diagnosing the exact hardware failure
- claiming operational deployment

---

## Files Relevant to Current Work

Main notebook:
notebooks/01_dataset_inspection.ipynb

Dataset source folder:
Desktop/SAT/OPSSAT-AD

Important repository documentation:
docs/data_card.md
references/decision_log.md
docs/project_map.md

---

## Important Project Decisions

- OPSSAT-AD 2025 remains the primary research foundation.
- RESPOND is contextual ISTRAC/ISRO material, not the primary research paper.
- The core models remain the three agreed approaches.
- Explainability is limited to channel/signal-level evidence.
- No unsupported ISRO/ISTRAC affiliation claim.
- No physical root-cause claim.
- No unnecessary additional dataset or model.
- Do not skip fundamentals simply to catch up with the schedule.
- Preserve reproducibility and document important decisions.

---

## Day 2 Status Archive

The earlier Day 2 checklist and next-step notes were historical snapshots. Their tasks were subsequently completed in the dated entries below; current progress is summarized at the top of this file.

## Task 1 — Completed

- Documented what dataset.csv represents.
- Documented what segments.csv represents.
- Established the relationship between fragment identifiers across the two files.
- Distinguished the raw time-series telemetry representation from the
  fragment-level handcrafted-feature representation.

Files changed:
- notebooks/01_dataset_inspection.ipynb

---

## Task 2 — Completed

- Identified label/anomaly-related fields.
- Identified the train/test indicator.
- Identified fragment/segment identifiers.
- Identified channel identifiers.
- Identified raw telemetry fields.
- Identified the 18 documented handcrafted features in dataset.csv.
- Distinguished metadata/identifiers from candidate predictive features.
- Unconfirmed label encodings, sampling semantics and telemetry units remain
  marked ⚠️ Needs verification.

Files changed:
- notebooks/01_dataset_inspection.ipynb
- docs/project_context.md

---

## Current Next Step

Task 3:
Check data types, missing values, duplicates, class balance,
fragment lengths and basic ranges.

---

## Context Maintenance

After every completed task:
1. Record what was completed.
2. Record important findings.
3. Record files changed.
4. Record important decisions.
5. Record the next task.

### Task 3 — Completed

- Checked data types for dataset.csv and segments.csv.
- dataset.csv contains 13 integer, 9 floating-point and 1 string column.
- segments.csv contains 4 integer, 1 floating-point and 3 string columns.
- No explicit missing values were found in either CSV.
- No exact duplicate rows were found in either CSV.
- dataset.csv contains 434 anomaly=1 fragments (20.44%) and 1,689 anomaly=0 fragments (79.56%).
- segments.csv contains 100,264 anomaly=1 samples (33.04%) and 203,229 anomaly=0 samples (66.96%).
- The differing anomaly proportions are reported at different granularities: fragment level in dataset.csv and raw-sample level in segments.csv.
- segments.csv fragment lengths range from 8 to 1,040 samples, with mean 142.95 and median 70 samples.
- The dataset.csv len field matches the observed number of samples in segments.csv for all 2,123 fragments.
- All dataset.csv segments have corresponding raw telemetry, and all raw segments have corresponding dataset.csv records.
- Observed raw telemetry values in segments.csv range from -0.000101 to 1.5708.
- Basic numerical ranges for dataset.csv fields were checked.
- The exact semantic relationship between label and anomaly remains ⚠️ Needs verification.

Files changed:
- notebooks/01_dataset_inspection.ipynb
- docs/project_context.md

Next task:
Task 4 — Create the data dictionary for fields that will actually be used.

### Task 4 — Completed

- Created the project data dictionary for the relevant fields in dataset.csv and segments.csv.
- Documented field roles, observed data types, descriptions and project use.
- Explicitly documented the 18 handcrafted features in dataset.csv.
- Distinguished raw telemetry, identifiers, metadata, labels and split information.
- Unresolved semantic details remain marked ⚠️ Needs verification.
- The data dictionary documents current field roles but does not define the final model feature-selection or preprocessing decisions.

Files changed:
- docs/data_dictionary.md
- docs/project_context.md

Next task:
Task 5 — Plot several normal and anomalous telemetry fragments.

### Task 5 — Completed

- Plotted several representative telemetry fragments from the observed anomaly=0 and anomaly=1 categories.
- Plots use the sample-level telemetry representation in segments.csv.
- Fragments are grouped by segment and ordered by timestamp before plotting.
- Telemetry value is plotted against the ordered time/sample sequence.
- Visual inspection was used for dataset understanding only and not for physical root-cause diagnosis.
- Any unresolved anomaly-encoding semantics remain marked ⚠️ Needs verification.

Files changed:
- notebooks/01_dataset_inspection.ipynb
- docs/project_context.md

Next task:
[Update this after we confirm the remaining Friday task order.]

### Task 6 — Completed

- Added the required note distinguishing the sample-level temporal representation in segments.csv from the fragment-level handcrafted-feature representation in dataset.csv.
- Documented that segments.csv preserves the ordered telemetry samples, while dataset.csv provides derived fragment-level numerical characteristics.
- The distinction is documented without making final model-input or preprocessing decisions.

Files changed:
- notebooks/01_dataset_inspection.ipynb
- docs/project_context.md

At that point, the Friday learning topics and Explain-It Check were still listed as pending. Sunday buffer/revision work is recorded in the dated Sunday entry below; the learner Explain-It Check still requires the user's own explanation.

## Saturday 10 Oct - Task 1: Channel Behaviour EDA

- Completed channel-level EDA for the nine observed telemetry channels using the existing OPSSAT-AD `segments.csv` data.
- No missing timestamps or telemetry values were observed within any channel, consistent with Friday's full-table check.
- Observed channel ranges vary; the overall observed range is -0.000101 to 1.5708. No telemetry units or spacecraft operating limits are inferred.
- Observed `sampling` field values are 1 and 5. Timestamp-derived median intervals within fragments vary by channel; the field's exact semantics remain marked ⚠️ Needs verification.
- Fragment lengths and value distributions vary by channel and recorded anomaly category; these comparisons are descriptive and do not establish physical faults or root causes.
- Added channel summary tables and two Matplotlib figures to the existing notebook. No raw CSV was modified.

Files changed:
- notebooks/01_dataset_inspection.ipynb
- docs/project_context.md

Next: Confirm the next Saturday task from the project plan.

### Saturday Task 2 — Completed

- Compared raw sample-level telemetry from segments.csv with the corresponding fragment-level fields in dataset.csv.
- Recomputed fragment length, mean, variance and standard deviation from the raw telemetry.
- Fragment length and mean matched up to floating-point precision.
- Initial variance and standard-deviation differences were caused by using the default sample-statistics convention (`ddof=1`).
- Recomputed variance and standard deviation using `ddof=0`; maximum absolute differences were effectively zero.
- The supplied len, mean, var and std fields are therefore consistent with the raw telemetry when the same statistical convention is used.
- Specialized handcrafted features were not reverse-engineered without needing their exact definitions.
- No final model representation, preprocessing or feature-selection decision was made.

Key findings:
- Raw `len`, `mean`, `var` and `std` are consistent with the corresponding fields in dataset.csv.
- The supplied variance and standard deviation use a convention consistent with `ddof=0`.
- The handcrafted representation is consistent for these statistics but does not preserve the complete temporal sequence.

Files changed:
- notebooks/01_dataset_inspection.ipynb
- docs/project_context.md

Next task:
Task 3 — Identify at least three data-quality challenges and document how each will be handled.

### Saturday 10 Oct — Task 3: Data-Quality Challenges

Completed identification and documentation of four data-quality/pipeline
challenges from the existing OPSSAT-AD EDA:

1. Unequal fragment lengths: 8–1,040 samples per fragment; median 70.
2. Class imbalance: 434/2,123 dataset fragments (20.44%) are anomaly-labelled.
3. Sampling/timestamp variability: observed sampling values are 1 and 5;
   timestamp-derived intervals are not uniformly regular.
4. Channel scale/range differences: observed channel value ranges differ
   substantially.

Documented observed evidence, why each issue matters, likely pipeline impact,
and proposed handling in `notebooks/01_dataset_inspection.ipynb`.

No data transformations, model training, new datasets, or final preprocessing
decisions were introduced. Uncertain semantics remain marked
⚠️ Needs verification.

Next task: Saturday 10 Oct — Task 4.
### Saturday 10 Oct — Task 4: Initial Report Figures

Completed the initial report figures required for the EDA stage.

Figures added/reused in `notebooks/01_dataset_inspection.ipynb`:
1. Representative normal telemetry fragment.
2. Representative anomalous telemetry fragment.
3. Fragment counts by observed anomaly category.
4. Basic data-quality checks for `dataset.csv` and `segments.csv`, showing explicit missing values and exact duplicate rows.
5. Fragment-level relationship between mean and standard deviation.

The figures are descriptive and intended for the initial project report. They support understanding of class distribution, basic data quality, representative telemetry behaviour, and relationships among handcrafted features.

No physical spacecraft fault, root cause, or causal relationship is inferred from these figures. The observed `anomaly` categories are treated as recorded dataset categories.

No raw CSV files were modified, and no model training or new preprocessing decisions were introduced.

Next task: Saturday 10 Oct — Task 5: Freeze initial data-preparation decisions in the README/research log.

### Saturday 10 Oct — Task 5: Initial Data-Preparation Decisions

- Recorded initial preparation decisions supported by the completed EDA in the README, decision log, and this context file.
- Preserve the raw source files and published train/test membership; retain fragment boundaries, timestamps, and channel identity during future analysis.
- Keep fragment-level `dataset.csv` features distinct from sample-level temporal `segments.csv`. The supplied `len`, `mean`, `var`, and `std` agree with raw samples when variance uses `ddof=0`; this does not establish that the temporal sequence is dispensable.
- Report anomaly-category balance with its counting unit and include per-class evaluation; observed fragment- and sample-level proportions differ.
- EDA describes unequal fragment lengths, timestamp interval variation, and differing channel ranges. It does not choose the model representation, length/window strategy, resampling or gap policy, scaling, feature selection, or training/threshold handling; these remain deferred.
- Exact `label`/`anomaly` relationship and encoding, `sampling` meaning, timestamp conventions, and physical units/limits remain ⚠️ Needs verification. Observed value ranges are not physical limits, and category plots do not establish fault causes.
- No models were trained, no data was transformed, and no raw CSV was modified.

Files changed:
- README.md
- references/decision_log.md
- docs/project_context.md

Next task: Confirm from the project plan.


### Sunday 11 October 2026 - Reproducible Data Pipeline + Revision/Buffer

#### Implementation and verification

- Added a reusable loader and validation/splitting component in `src/data/opssat_pipeline.py` and a runnable example in `notebooks/02_data_pipeline_demo.py`.
- The component checks expected file shapes and ordered columns, missing values, observed `anomaly`/`train` values, fragment identifiers, per-fragment metadata consistency, and whether `dataset.csv.len` matches raw sample counts. It returns separate fragment-level and sample-level train/test objects and removes the `train` field from the returned tables.
- No learned transformation, normalization, or model was applied. The loader therefore does not fit preprocessing on test rows; scaling and sequence representation remain deferred as specified by the Saturday preparation decisions.
- Ran the demo successfully against the local OPSSAT-AD files. It returned 1,594 train and 529 test fragments, plus 225,178 train and 78,315 test samples.
- Added the Data Pipeline section to `README.md`. The included OPSSAT-AD `modeling_examples.ipynb` uses `train=1` for training and `train=0` for test, corroborating the pipeline mapping. The demo returned 1,594 training fragments and 529 test fragments. The paper text states 1,494 training fragments, while its per-class counts (1,273 + 321) and total (2,123) imply 1,594; this source discrepancy remains ⚠️ Needs verification.
- No raw CSVs were changed.

#### Week 1 buffer and final revision

- Used the buffer to revisit the earlier Friday learning topics recorded in this file: NumPy array shapes/indexing; Pandas Series/DataFrame filtering and groupby; missing values and class imbalance; and time-series plotting.
- Revisited NumPy shapes/indexing and sequence windows: dimensions describe axes such as samples, time steps, and features; reshape changes the view/arrangement only when element counts are compatible, and must not silently mix fragment boundaries.
- Revisited Pandas Series/DataFrame filtering and groupby: Boolean masks with `.loc` select rows explicitly, while `groupby` supports fragment/channel summaries without confusing sample-level and fragment-level counts.
- Revisited missingness, class imbalance, and time-series plotting: report missingness explicitly, distinguish class proportions by counting unit, and retain timestamps when inspecting temporal traces.
- Revisited normalization and fit/transform: any learned scale parameters must be fit on training data only, then applied unchanged to test data. This loader fits no such parameters and applies no normalization.
- Revisited published split and leakage prevention: retain the provided split and do not use test rows to fit transformations, select features, or tune thresholds. Validation of file structure is not a learned preprocessing fit.
- Explain-It Check prompt from the plan: explain the path from the downloaded CSVs through validation and the published split to clean train/test objects, then explain how future preprocessing avoids test leakage. The learner's own response has not yet been recorded, so the check is **pending** and Sunday is not fully closed out.

Files changed for Sunday pipeline work:
- `src/data/opssat_pipeline.py`
- `notebooks/02_data_pipeline_demo.py`
- `README.md`
- `docs/project_context.md`

Next planned task: Monday 12 October - Define baseline and evaluation, after the pending Explain-It Check and review of the reported count discrepancy.

### Statistical Baseline and Shared Evaluation — Completed 

- Implemented the first core anomaly-detection approach: a statistical/threshold baseline.
- Used the OPSSAT-AD fragment-level representation with 18 handcrafted numerical features.
- Excluded segment, anomaly, channel, and sampling from the statistical feature vector.
- Fitted feature means and standard deviations using the 1,273 nominal training fragments only.
- Used absolute z-scores and defined each fragment's anomaly score as the maximum absolute z-score across the selected features.
- Calibrated the threshold as the 99th percentile of nominal training anomaly scores.
- Locked threshold: 7.235218558408143.
- Test data and test labels were not used for fitting or threshold calibration.
- The baseline is label-informed because training labels are used to define the nominal reference set.
- Added a reusable fragment-level evaluation function for the seven planned metrics.
- Current precision-recall summary uses scikit-learn `average_precision_score`; later reporting should preserve this implementation detail when comparing models.
- Added confusion-matrix, ROC, precision-recall, and anomaly-score-distribution figures.
- The score-distribution figure displays the lower 95% of test scores for readability only; evaluation uses all scores.

Test results:
- AUCPR/AP: 0.7362
- AUROC: 0.7817
- Accuracy: 0.8979
- F1: 0.7097
- Precision: 0.9041
- Recall: 0.5841
- MCC: 0.6741

Confusion matrix:
- TN: 409
- FP: 7
- FN: 47
- TP: 66

Interpretation:
- The locked baseline has high precision but moderate recall.
- It produces relatively few false-positive anomaly predictions while missing 47 of 113 labelled anomalous test fragments.
- Statistical deviations are treated as anomaly evidence only and are not interpreted as verified physical root causes.

Files added/changed:
- src/models/statistical_baseline.py
- src/evaluation/metrics.py
- src/evaluation/plots.py
- notebooks/02_data_pipeline_demo.py
- figures/statistical_confusion_matrix.png
- figures/statistical_roc_curve.png
- figures/statistical_precision_recall_curve.png
- figures/statistical_score_distribution.png
- report/statistical_baseline_results.md
- docs/project_context.md

Deferred/pending:
- Earlier learner Explain-It Check remains pending.
- OPSSAT-AD paper training-count discrepancy remains ⚠️ Needs verification.
- No Isolation Forest, LSTM Autoencoder, Transformer, or explainability implementation was started as part of this task.

Next task:
- Continue according to the approved project plan; do not start a later model until its scheduled task.

### Saturday 05 Dec 2026 — Isolation Forest + Baseline Error Analysis

#### Isolation Forest implementation

- Reproduced the locked statistical baseline successfully before beginning the new experiment.
- Used the same 18 OPSSAT-AD fragment-level handcrafted features as the statistical baseline.
- Preserved the published OPSSAT-AD train/test split.
- Created an internal stratified 80/20 split from the 1,594 published training fragments:
  - model-training: 1,275 fragments
  - validation: 319 fragments
- Isolation Forest fitting used feature values only; anomaly labels were used for stratification and validation-based model selection.
- Standardized anomaly-score direction so that larger values indicate stronger anomaly evidence.
- No additional feature scaling was applied.

#### Validation search

- Evaluated three predefined Isolation Forest configurations:
  1. 100 estimators, max_samples=auto
  2. 200 estimators, max_samples=auto
  3. 200 estimators, max_samples=0.8
- Evaluated threshold quantiles 0.80, 0.85, 0.90, 0.95 and 0.99 for each configuration.
- Completed 15 validation combinations.
- Validation F1 was defined as the model-selection criterion before final test evaluation.
- Selected configuration:
  - n_estimators = 100
  - max_samples = auto
  - random_state = 42
  - contamination = auto
  - threshold quantile = 0.80
- Selected validation F1 = 0.3125.

#### Final locked Isolation Forest

- Refit the selected configuration using the complete 1,594-fragment published training split.
- Recomputed the numerical threshold using the locked 0.80 training-score quantile.
- Final numerical threshold = 0.44874036520603944.
- No test-driven tuning was performed.

Locked OPSSAT-AD test results:
- AUCPR/AP = 0.3718
- AUROC = 0.6347
- Accuracy = 0.6975
- F1 = 0.2982
- Precision = 0.2957
- Recall = 0.3009
- MCC = 0.1055

Confusion matrix:
- TN = 335
- FP = 81
- FN = 79
- TP = 34

#### Comparison with statistical baseline

Statistical baseline:
- AUCPR/AP = 0.7362
- AUROC = 0.7817
- Accuracy = 0.8979
- F1 = 0.7097
- Precision = 0.9041
- Recall = 0.5841
- MCC = 0.6741

Under the current fragment-level representation and predefined validation-search procedure, the locked statistical baseline substantially outperformed the locked universal Isolation Forest.

This result does not establish that Isolation Forest is generally inferior as an anomaly-detection method.

#### Disagreement and error analysis

- Models agreed on 415/529 test fragments.
- Models disagreed on 114/529 test fragments.
- Statistical-only anomaly predictions: 36.
- Isolation-Forest-only anomaly predictions: 78.

Comparison outcomes:
- Both correct: 365
- Statistical baseline correct / Isolation Forest wrong: 110
- Isolation Forest correct / statistical baseline wrong: 4
- Both wrong: 50

Isolation Forest errors:
- False positives: 81
- False negatives: 79

Representative false-positive and false-negative raw telemetry fragments were inspected. Observations were restricted to visible signal patterns and plausible model-level explanations; no physical spacecraft root-cause claims were made.

#### Channel-level findings

Isolation Forest errors were unevenly distributed across telemetry channels.

Notable observations:
- CADC0872: 26 FN, 1 FP
- CADC0873: 26 FN, 1 FP
- CADC0884: 0 FN, 20 FP
- CADC0892: 4 FN, 23 FP
- CADC0894: 0 FN, 13 FP

These results suggest that channel-dependent feature distributions may influence the behaviour of the universal Isolation Forest detector. This is a hypothesis motivated by error analysis, not an established causal explanation.

#### Deferred / optional follow-up

- Investigate channel-specific Isolation Forest detectors using a predefined train/validation procedure.
- Motivation: the universal detector showed strongly channel-dependent FP/FN patterns, and OPSSAT-AD 2025 also considers universal versus specialized/channel-wise detector strategies.
- This follow-up was NOT performed in the current milestone.
- It is NOT required before proceeding with the remaining core model(s).
- Revisit only after the core system is stable and if the approved project plan/time permits.
- Do not mark this follow-up as completed.

#### Files changed / added

- src/models/isolation_forest.py
- src/evaluation/error_analysis.py
- notebooks/03_isolation_forest.py
- report/isolation_forest_results.md
- docs/project_context.md
- results/isolation_forest_errors.csv [if tracked]
- results/model_disagreements.csv [if tracked]

Generated figures remain under the ignored figures directory.

#### Pending / unchanged

- Earlier learner Explain-It Check remains pending unless separately completed.
- OPSSAT-AD paper training-count discrepancy remains ⚠️ Needs verification.
- No LSTM Autoencoder implementation was started.
- No Transformer implementation was started.

Next task:
- Follow the next scheduled task in the approved project plan.