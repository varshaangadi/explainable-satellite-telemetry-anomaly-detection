# Statistical Baseline Results

## Experiment Configuration

- Dataset: OPSSAT-AD
- Representation: Fragment-level handcrafted features
- Number of input features: 18
- Excluded fields: segment, anomaly, channel, sampling
- Reference distribution: Nominal training fragments only
- Number of nominal reference fragments: 1,273
- Statistical standardization: Absolute z-score
- Standard deviation convention: ddof=0
- Fragment anomaly score: Maximum absolute z-score across the 18 features
- Threshold calibration: 99th percentile of nominal training anomaly scores
- Locked threshold: 7.235218558408143
- Test fragments: 529
- Test labels used only for final evaluation

## Test Results

| Model | AUCPR* | AUROC | Accuracy | F1 | Precision | Recall | MCC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Statistical Baseline | 0.7362 | 0.7817 | 0.8979 | 0.7097 | 0.9041 | 0.5841 | 0.6741 |

*Current implementation uses scikit-learn `average_precision_score` for the precision-recall summary. The exact reporting terminology should remain explicit in later comparisons.

## Confusion Matrix

| | Predicted Nominal | Predicted Anomalous |
|---|---:|---:|
| Actual Nominal | 409 | 7 |
| Actual Anomalous | 47 | 66 |

## Interpretation

The statistical baseline achieved high precision (0.9041), indicating that most fragments predicted as anomalous were labelled anomalous in the OPSSAT-AD test set. Recall was lower (0.5841), showing that the detector missed a substantial proportion of labelled anomalous fragments.

The confusion matrix shows 409 true negatives, 7 false positives, 47 false negatives, and 66 true positives. The selected threshold therefore produces relatively few false-positive anomaly predictions but is conservative enough to miss some anomalies.

The anomaly-score distribution shows that nominal fragments are concentrated primarily at lower scores, while a subset of anomalous fragments receives substantially higher scores. The two classes nevertheless overlap, which limits complete separation using this statistical score.

The score-distribution figure displays the lower 95% of test anomaly scores for readability. All predictions and evaluation metrics were calculated using the complete, untruncated anomaly scores.

## Strengths

- Simple and computationally inexpensive.
- Provides an interpretable statistical reference.
- Produces relatively few false-positive anomaly predictions at the locked threshold.
- Establishes a reproducible baseline for comparison with the later core models.

## Limitations

- Recall is moderate, with 47 of 113 labelled anomalous test fragments missed.
- The maximum absolute z-score allows a single highly deviating feature to dominate a fragment's score.
- The baseline uses handcrafted fragment-level features and does not directly model the full temporal sequence.
- The nominal reference is label-informed because known nominal training fragments are used to estimate the reference distribution.
- Statistical feature deviations provide evidence of unusual telemetry behaviour but do not establish physical spacecraft root causes.