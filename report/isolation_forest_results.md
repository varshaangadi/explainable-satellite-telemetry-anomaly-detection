# Isolation Forest Results and Error Analysis

## 1. Experiment Configuration

The Isolation Forest experiment used the OPSSAT-AD fragment-level handcrafted-feature representation. The same 18 numerical features used by the statistical baseline were retained so that the two approaches could be evaluated on a consistent representation.

The published OPSSAT-AD split was preserved:

- Training fragments: 1,594
- Test fragments: 529
- Input features: 18 handcrafted numerical features
- Random state: 42
- Isolation Forest score convention: higher score indicates stronger anomaly evidence

The fields `segment`, `anomaly`, `channel`, and `sampling` were not used as Isolation Forest input features. Fragment identifiers and channel information were retained separately for later error analysis.

No additional feature scaling was applied for the Isolation Forest experiment.

---

## 2. Train/Validation Procedure

The 1,594 published training fragments were internally divided into model-training and validation subsets using an 80/20 stratified split.

The resulting split was:

- Model-training fragments: 1,275
  - Nominal: 1,018
  - Anomalous: 257
- Validation fragments: 319
  - Nominal: 255
  - Anomalous: 64

The recorded anomaly labels were used to preserve class proportions during the stratified split and to evaluate candidate configurations on the validation subset.

The Isolation Forest fitting procedure itself received only the 18 input features and did not use anomaly labels.

The published 529-fragment test set was not used during model or threshold selection.

---

## 3. Validation Search

A deliberately small predefined parameter search was performed rather than an exhaustive hyperparameter optimization.

Three Isolation Forest configurations were evaluated:

1. `n_estimators = 100`, `max_samples = "auto"`
2. `n_estimators = 200`, `max_samples = "auto"`
3. `n_estimators = 200`, `max_samples = 0.8`

For each configuration, five candidate threshold quantiles were considered:

- 0.80
- 0.85
- 0.90
- 0.95
- 0.99

This resulted in 15 validation combinations.

For each fitted Isolation Forest, continuous anomaly scores were generated. Scikit-learn's score direction was reversed so that the project consistently uses:

> Higher score = stronger anomaly evidence.

Candidate numerical thresholds were calculated from the model-training anomaly-score distribution. The validation labels were then used to evaluate the candidate operating thresholds.

Validation F1 was defined in advance as the model-selection criterion.

---

## 4. Selected Configuration

The highest validation F1 was obtained using:

- `n_estimators = 100`
- `max_samples = "auto"`
- `random_state = 42`
- `contamination = "auto"`
- Threshold quantile = 0.80
- Validation threshold = 0.4500979127773134
- Validation F1 = 0.3125
- Validation Precision = 0.3125
- Validation Recall = 0.3125
- Validation AUROC = 0.6409
- Validation AUCPR/AP = 0.3320
- Validation MCC = 0.1400

Validation confusion matrix:

| | Predicted Nominal | Predicted Anomalous |
|---|---:|---:|
| Actual Nominal | 211 | 44 |
| Actual Anomalous | 44 | 20 |

After configuration selection, the configuration and threshold-quantile rule were locked.

The final Isolation Forest was then fitted using the complete 1,594-fragment published training split. The numerical threshold was recalculated from the complete training-score distribution using the already selected 0.80 quantile.

Final numerical threshold:

**0.44874036520603944**

No configuration or threshold tuning was performed using the published test results.

---

## 5. Locked Test Results

The locked Isolation Forest was evaluated on the same 529 OPSSAT-AD test fragments used for the statistical baseline.

| Model | AUCPR/AP* | AUROC | Accuracy | F1 | Precision | Recall | MCC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Statistical Baseline | 0.7362 | 0.7817 | 0.8979 | 0.7097 | 0.9041 | 0.5841 | 0.6741 |
| Isolation Forest | 0.3718 | 0.6347 | 0.6975 | 0.2982 | 0.2957 | 0.3009 | 0.1055 |

\*The current precision-recall summary is calculated using scikit-learn's `average_precision_score`. This implementation detail should remain consistent when later models are compared.

### Isolation Forest Confusion Matrix

| | Predicted Nominal | Predicted Anomalous |
|---|---:|---:|
| Actual Nominal | 335 | 81 |
| Actual Anomalous | 79 | 34 |

Therefore:

- True Negatives (TN): 335
- False Positives (FP): 81
- False Negatives (FN): 79
- True Positives (TP): 34

The Isolation Forest produced substantial numbers of both false-positive and false-negative predictions.

Under the current fragment-level representation and predefined validation-search procedure, the locked statistical baseline substantially outperformed the locked universal Isolation Forest on the OPSSAT-AD test split.

This result is specific to the current experiment and does not establish that Isolation Forest is generally inferior as an anomaly-detection method.

---

## 6. Model Disagreement Analysis

The statistical baseline and Isolation Forest agreed on 415 of the 529 test fragments and disagreed on 114.

Prediction relationships were:

- Agreement: 415
- Isolation-Forest-only anomaly prediction: 78
- Statistical-only anomaly prediction: 36

The correctness comparison across all test fragments was:

- Both models correct: 365
- Statistical baseline correct and Isolation Forest incorrect: 110
- Isolation Forest correct and statistical baseline incorrect: 4
- Both models incorrect: 50

Among the 114 fragments where the two models disagreed, the statistical baseline matched the recorded OPSSAT-AD test label in 110 cases, whereas Isolation Forest matched it in 4 cases.

This indicates a substantial difference in how the two approaches respond to the same fragment-level handcrafted representation.

---

## 7. Representative Error Analysis

Representative false-positive and false-negative Isolation Forest predictions were inspected using their corresponding raw telemetry traces.

The observations below describe visible signal characteristics and plausible model-level behaviour only. They do not establish physical spacecraft faults or root causes.

### 7.1 False Negatives

#### Segment 13 — CADC0872

- Actual label: Anomalous
- Isolation Forest prediction: Nominal
- Isolation Forest score: approximately 0.351

The trace shows a gradual rise from negative values toward a positive region, followed by an abrupt transition to an extended approximately zero-valued interval. A later transition is followed by a gradual decline.

Although the raw temporal sequence contains visible structural changes, the derived 18-dimensional feature combination was not sufficiently isolated to exceed the locked Isolation Forest threshold.

#### Segment 20 — CADC0872

- Actual label: Anomalous
- Isolation Forest prediction: Nominal
- Isolation Forest score: approximately 0.350

The fragment contains a broad rise and decline followed by an extended approximately zero-valued interval and a later abrupt transition into negative values.

The fragment-level handcrafted-feature combination remained below the Isolation Forest decision threshold despite the visible temporal structure.

#### Segment 21 — CADC0872

- Actual label: Anomalous
- Isolation Forest prediction: Nominal
- Isolation Forest score: approximately 0.397

The trace contains a gradual rise, an approximately zero-valued interval, a sharp isolated positive spike, and a subsequent broader positive region followed by decline.

The statistical baseline assigned this fragment a substantially elevated anomaly score and classified it as anomalous, while Isolation Forest classified it as nominal.

A localized unusual pattern may strongly influence an individual handcrafted statistic while the overall multidimensional feature vector remains insufficiently isolated for Isolation Forest. The specific feature responsible for the statistical score was not established during this task.

### 7.2 False Positives

#### Segment 218 — CADC0872

- Actual label: Nominal
- Isolation Forest prediction: Anomalous
- Isolation Forest score: approximately 0.536

The trace appears comparatively smooth, with a gradual rise, a broad maximum, and a gradual decline without an obvious sharp localized event.

Its overall handcrafted-feature combination was nevertheless sufficiently isolated to exceed the Isolation Forest threshold. Fragment length and duration are among the included features and may contribute to its position in feature space, but the responsible feature combination was not established.

#### Segment 221 — CADC0892

- Actual label: Nominal
- Isolation Forest prediction: Anomalous
- Isolation Forest score: approximately 0.492

This is a relatively short fragment containing an approximately zero-valued beginning and end with a smooth broad central peak.

The short, concentrated profile may occupy a relatively sparse region of the universal 18-dimensional handcrafted-feature space, causing Isolation Forest to flag the fragment despite its nominal dataset label.

#### Segment 224 — CADC0892

- Actual label: Nominal
- Isolation Forest prediction: Anomalous
- Isolation Forest score: approximately 0.550

The fragment displays a similar short single-peak profile with approximately zero-valued regions at the ends.

Its feature combination was classified as unusual by the universal Isolation Forest despite the recorded nominal label.

---

## 8. Channel-Level Error Analysis

Isolation Forest errors were not evenly distributed across the nine telemetry channels.

| Channel | Correct | False Negative | False Positive |
|---|---:|---:|---:|
| CADC0872 | 105 | 26 | 1 |
| CADC0873 | 126 | 26 | 1 |
| CADC0874 | 38 | 11 | 3 |
| CADC0884 | 16 | 0 | 20 |
| CADC0886 | 3 | 1 | 0 |
| CADC0888 | 33 | 11 | 20 |
| CADC0890 | 2 | 0 | 0 |
| CADC0892 | 26 | 4 | 23 |
| CADC0894 | 20 | 0 | 13 |

Several distinct patterns were observed.

CADC0872 and CADC0873 were dominated by false-negative errors, each producing 26 false negatives but only one false positive.

In contrast:

- CADC0884 produced 20 false positives and no false negatives.
- CADC0892 produced 23 false positives and four false negatives.
- CADC0894 produced 13 false positives and no false negatives.

The model-disagreement analysis showed a related pattern:

| Channel | Agree | Isolation Forest Only | Statistical Only |
|---|---:|---:|---:|
| CADC0872 | 122 | 2 | 8 |
| CADC0873 | 138 | 1 | 14 |
| CADC0874 | 41 | 5 | 6 |
| CADC0884 | 16 | 20 | 0 |
| CADC0886 | 4 | 0 | 0 |
| CADC0888 | 38 | 18 | 8 |
| CADC0890 | 2 | 0 | 0 |
| CADC0892 | 30 | 23 | 0 |
| CADC0894 | 24 | 9 | 0 |

For CADC0884 and CADC0892, all observed disagreements were Isolation-Forest-only anomaly predictions.

These findings establish that the universal Isolation Forest's errors are unevenly distributed across telemetry channels.

They suggest that channel-dependent feature distributions may influence the behaviour of the universal detector. This is a hypothesis motivated by the observed error distribution and is not an established causal explanation.

---

## 9. Comparison With the Statistical Baseline

The statistical baseline and Isolation Forest use the same 18 fragment-level handcrafted features but define unusualness differently.

The statistical baseline measures standardized feature deviations and uses the maximum absolute z-score as the fragment anomaly score.

Isolation Forest instead uses random feature-space partitioning and identifies observations that are relatively easy to isolate.

In the current experiment, the statistical baseline produced:

- substantially higher F1;
- substantially higher precision;
- higher recall;
- higher AUROC;
- higher precision-recall summary;
- substantially fewer false positives;
- fewer false negatives.

The disagreement analysis further showed that the statistical baseline was correct on 110 of the 114 test fragments where the two models produced different predictions.

This comparison is specific to the current OPSSAT-AD representation and predefined experimental procedures.

---

## 10. Limitations

The current Isolation Forest experiment has several limitations:

- The hyperparameter search was intentionally small rather than exhaustive.
- Validation labels were used for model/threshold selection through validation F1.
- A single universal Isolation Forest was fitted across fragments from all nine telemetry channels.
- All 18 selected handcrafted features were used.
- The model operates on fragment-level summary characteristics rather than directly modelling the complete temporal sequence.
- The qualitative error analysis inspected only a small number of representative false-positive and false-negative fragments.
- Observed signal characteristics and feature-space behaviour do not establish physical spacecraft root causes.
- Test results were not used to expand or retune the parameter search.

---

## 11. Deferred / Optional Follow-up

The universal Isolation Forest showed strongly uneven error patterns across telemetry channels.

For example:

- CADC0872 and CADC0873 were dominated by false-negative errors.
- CADC0884, CADC0892 and CADC0894 showed substantially more false-positive behaviour.

A future optional experiment may investigate **channel-specific Isolation Forest detectors** using a predefined train/validation procedure.

This follow-up is motivated by:

1. the channel-dependent error distribution observed in the current implementation; and
2. the universal-versus-specialized detector distinction considered in the OPSSAT-AD benchmark.

The channel-specific experiment was **not performed during the current milestone** and should not be reported as completed.

It is **not required before proceeding with the remaining core model work**. It should be reconsidered only after the core system is stable and if the approved project plan, available time, and research value justify the additional experiment.

---

## 12. Main Finding

Under the current OPSSAT-AD fragment-level representation and predefined validation-search procedure, the statistical baseline substantially outperformed the universal Isolation Forest.

The error analysis additionally showed that Isolation Forest's false-positive and false-negative behaviour varied substantially across telemetry channels.

These findings provide a reproducible comparison between two distinct anomaly-detection approaches and motivate, but do not require, a future channel-specific Isolation Forest investigation.