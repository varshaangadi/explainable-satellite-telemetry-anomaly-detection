from pathlib import Path
import sys

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

# ---------------------------------------------------------
# Project setup
# ---------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))


from src.data.opssat_pipeline import load_opssat_data
from src.evaluation.metrics import evaluate_anomaly_detector
from src.models.isolation_forest import IsolationForestDetector
from src.models.statistical_baseline import FEATURE_COLUMNS
from src.models.statistical_baseline import StatisticalBaseline
from src.evaluation.error_analysis import (
    create_error_analysis_plots,
)
from src.evaluation.error_analysis import (
    create_error_analysis_plots,
    plot_model_comparison,
)

# ---------------------------------------------------------
# Dataset location
# ---------------------------------------------------------

# Keep this consistent with 02_data_pipeline_demo.py.
data_dir = Path.home() / "Desktop" / "SAT" / "OPSSAT-AD"


# ---------------------------------------------------------
# Load OPSSAT-AD
# ---------------------------------------------------------

data = load_opssat_data(data_dir)

train_fragments = data.train.fragments


# ---------------------------------------------------------
# Prepare features and labels
# ---------------------------------------------------------

# X contains only the same 18 handcrafted features
# used by the statistical baseline.
X = train_fragments[FEATURE_COLUMNS]

# y contains the recorded anomaly labels.
#
# IMPORTANT:
# y is NOT passed into IsolationForest.fit().
# It is used for:
# 1. stratifying the train/validation split
# 2. evaluating candidate configurations on validation data
y = train_fragments["anomaly"]


# ---------------------------------------------------------
# Internal train / validation split
# ---------------------------------------------------------

X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)


print("Isolation Forest internal split:")
print("Model-train:", X_train.shape)
print("Validation:", X_val.shape)

print("\nModel-train labels:")
print(y_train.value_counts().sort_index())

print("\nValidation labels:")
print(y_val.value_counts().sort_index())


# ---------------------------------------------------------
# Small predefined parameter search
# ---------------------------------------------------------

# We intentionally keep the search small.
#
# Trial 1:
# 100 trees with sklearn's automatic sample size.
#
# Trial 2:
# Increase the forest to 200 trees.
#
# Trial 3:
# Keep 200 trees but use 80% of model-training
# fragments when constructing each tree.
PARAMETER_TRIALS = [
    {
        "n_estimators": 100,
        "max_samples": "auto",
    },
    {
        "n_estimators": 200,
        "max_samples": "auto",
    },
    {
        "n_estimators": 200,
        "max_samples": 0.8,
    },
]


# Candidate threshold locations.
#
# Threshold VALUES are calculated from model-training
# anomaly scores only.
#
# Validation labels are then used to determine which
# candidate gives the best validation F1.
THRESHOLD_QUANTILES = [
    0.80,
    0.85,
    0.90,
    0.95,
    0.99,
]


# ---------------------------------------------------------
# Run validation trials
# ---------------------------------------------------------

trial_results = []

best_trial = None
best_f1 = -1.0


for trial_number, params in enumerate(
    PARAMETER_TRIALS,
    start=1,
):
    print(f"\nRunning Isolation Forest configuration " f"{trial_number}...")

    # Create the Isolation Forest.
    detector = IsolationForestDetector(
        n_estimators=params["n_estimators"],
        max_samples=params["max_samples"],
        random_state=42,
    )

    # TRAINING STEP
    #
    # Isolation Forest receives only X_train.
    # It does not receive y_train.
    detector.fit(X_train)

    # Generate continuous anomaly scores.
    #
    # Our IsolationForestDetector converts sklearn's
    # score direction so:
    #
    # higher score = stronger anomaly evidence
    train_scores = detector.score(X_train)
    val_scores = detector.score(X_val)

    # Try the five predefined threshold quantiles.
    for quantile in THRESHOLD_QUANTILES:
        # Calculate the numerical threshold using
        # MODEL-TRAINING scores only.
        threshold = np.quantile(
            train_scores,
            quantile,
        )

        # Convert validation scores into binary predictions.
        val_predictions = (val_scores > threshold).astype(int)

        # Evaluate on the validation subset.
        results, matrix = evaluate_anomaly_detector(
            y_val.to_numpy(),
            val_predictions,
            val_scores,
        )

        # Record this experiment.
        trial_record = {
            "trial": trial_number,
            "n_estimators": params["n_estimators"],
            "max_samples": params["max_samples"],
            "threshold_quantile": quantile,
            "threshold": threshold,
            **results,
        }

        trial_results.append(trial_record)

        # -------------------------------------------------
        # Model-selection rule
        # -------------------------------------------------
        #
        # Validation F1 is the predefined selection metric.
        #
        # TEST DATA IS NOT USED HERE.
        if results["F1"] > best_f1:
            best_f1 = results["F1"]

            best_trial = {
                **trial_record,
                "matrix": matrix,
            }


# ---------------------------------------------------------
# Display all validation trials
# ---------------------------------------------------------

trial_table = pd.DataFrame(trial_results)


print("\nIsolation Forest validation trials:")

print(
    trial_table[
        [
            "trial",
            "n_estimators",
            "max_samples",
            "threshold_quantile",
            "threshold",
            "AUCPR",
            "AUROC",
            "Accuracy",
            "F1",
            "Precision",
            "Recall",
            "MCC",
        ]
    ].to_string(index=False)
)


# ---------------------------------------------------------
# Display selected configuration
# ---------------------------------------------------------

print("\nSelected configuration:")

for key, value in best_trial.items():
    if key != "matrix":
        print(f"{key}: {value}")


print("\nValidation confusion matrix:")
print(best_trial["matrix"])


# ---------------------------------------------------------
# IMPORTANT
# ---------------------------------------------------------

print(
    "\nValidation search complete."
    "\nThe published OPSSAT-AD test set has not been "
    "used for model selection."
)

# ---------------------------------------------------------
# Final locked Isolation Forest
# ---------------------------------------------------------

print("\nFitting final locked Isolation Forest...")


# Selected configuration from validation.
FINAL_N_ESTIMATORS = best_trial["n_estimators"]
FINAL_MAX_SAMPLES = best_trial["max_samples"]
FINAL_THRESHOLD_QUANTILE = best_trial["threshold_quantile"]


# Use the COMPLETE published training feature set.
X_full_train = data.train.fragments[FEATURE_COLUMNS]

y_full_train = data.train.fragments["anomaly"].to_numpy()


# Create final model using the LOCKED configuration.
final_detector = IsolationForestDetector(
    n_estimators=FINAL_N_ESTIMATORS,
    max_samples=FINAL_MAX_SAMPLES,
    random_state=42,
)


# Fit on all 1,594 published training fragments.
final_detector.fit(X_full_train)


# ---------------------------------------------------------
# Recalculate numerical threshold on full training scores
# using the already-locked 0.80 quantile rule.
# ---------------------------------------------------------

full_train_scores = final_detector.score(X_full_train)

final_threshold = np.quantile(
    full_train_scores,
    FINAL_THRESHOLD_QUANTILE,
)


print("\nLocked final configuration:")
print(
    "n_estimators:",
    FINAL_N_ESTIMATORS,
)
print(
    "max_samples:",
    FINAL_MAX_SAMPLES,
)
print(
    "threshold quantile:",
    FINAL_THRESHOLD_QUANTILE,
)
print(
    "final numerical threshold:",
    final_threshold,
)

# ---------------------------------------------------------
# Final test evaluation
# ---------------------------------------------------------

X_test = data.test.fragments[FEATURE_COLUMNS]

y_test = data.test.fragments["anomaly"].to_numpy()


test_scores = final_detector.score(X_test)


test_predictions = (test_scores > final_threshold).astype(int)

test_results, test_matrix = evaluate_anomaly_detector(
    y_test,
    test_predictions,
    test_scores,
)

print("\nIsolation Forest TEST metrics:")

for name, value in test_results.items():
    print(f"{name}: {value:.4f}")


print("\nIsolation Forest TEST confusion matrix:")
print(test_matrix)

statistical_results = {
    "AUCPR": 0.7362,
    "AUROC": 0.7817,
    "Accuracy": 0.8979,
    "F1": 0.7097,
    "Precision": 0.9041,
    "Recall": 0.5841,
    "MCC": 0.6741,
}

comparison_table = pd.DataFrame(
    [
        {
            "Model": "Statistical Baseline",
            **statistical_results,
        },
        {
            "Model": "Isolation Forest",
            **test_results,
        },
    ]
)


print("\nLocked model comparison:")
print(comparison_table.to_string(index=False))

analysis_table = pd.DataFrame(
    {
        "segment": data.test.fragments["segment"].to_numpy(),
        "channel": data.test.fragments["channel"].to_numpy(),
        "actual": y_test,
        "isolation_score": test_scores,
        "isolation_prediction": test_predictions,
    }
)
analysis_table["error_type"] = "Correct"


analysis_table.loc[
    (analysis_table["actual"] == 0) & (analysis_table["isolation_prediction"] == 1),
    "error_type",
] = "FP"


analysis_table.loc[
    (analysis_table["actual"] == 1) & (analysis_table["isolation_prediction"] == 0),
    "error_type",
] = "FN"
print("\nIsolation Forest error counts:")
print(analysis_table["error_type"].value_counts())
print("\nExample false positives:")
print(analysis_table[analysis_table["error_type"] == "FP"].head(10))


print("\nExample false negatives:")
print(analysis_table[analysis_table["error_type"] == "FN"].head(10))

# ---------------------------------------------------------
# Reproduce locked statistical baseline predictions
# for disagreement analysis
# ---------------------------------------------------------

statistical_model = StatisticalBaseline()

statistical_model.fit(data.train.fragments)

statistical_threshold = statistical_model.calibrate_threshold(
    data.train.fragments,
    quantile=0.99,
)

statistical_scores = statistical_model.score(data.test.fragments)

statistical_predictions = statistical_model.predict(data.test.fragments)

analysis_table["statistical_score"] = statistical_scores.to_numpy()

analysis_table["statistical_prediction"] = statistical_predictions

analysis_table["disagreement"] = (
    analysis_table["statistical_prediction"] != analysis_table["isolation_prediction"]
)
disagreements = analysis_table[analysis_table["disagreement"]].copy()

print("\nModel disagreement count:")
print(len(disagreements))

print("\nExample disagreements:")
print(
    disagreements[
        [
            "segment",
            "channel",
            "actual",
            "statistical_prediction",
            "isolation_prediction",
            "statistical_score",
            "isolation_score",
        ]
    ].head(20)
)


def disagreement_type(row):
    if row["statistical_prediction"] == 1 and row["isolation_prediction"] == 0:
        return "Statistical only"

    if row["statistical_prediction"] == 0 and row["isolation_prediction"] == 1:
        return "Isolation Forest only"

    return "Agree"


analysis_table["prediction_relationship"] = analysis_table.apply(
    disagreement_type,
    axis=1,
)

print("\nPrediction relationship:")
print(analysis_table["prediction_relationship"].value_counts())


def disagreement_outcome(row):
    statistical_correct = row["statistical_prediction"] == row["actual"]

    isolation_correct = row["isolation_prediction"] == row["actual"]

    if statistical_correct and isolation_correct:
        return "Both correct"

    if statistical_correct and not isolation_correct:
        return "Statistical correct"

    if isolation_correct and not statistical_correct:
        return "Isolation Forest correct"

    return "Both wrong"


analysis_table["comparison_outcome"] = analysis_table.apply(
    disagreement_outcome,
    axis=1,
)

print("\nModel comparison outcomes:")
print(analysis_table["comparison_outcome"].value_counts())

error_table = analysis_table[analysis_table["error_type"].isin(["FP", "FN"])].copy()

error_table = error_table[
    [
        "segment",
        "channel",
        "actual",
        "statistical_prediction",
        "isolation_prediction",
        "statistical_score",
        "isolation_score",
        "error_type",
        "prediction_relationship",
        "comparison_outcome",
    ]
]

results_dir = REPO_ROOT / "results"

results_dir.mkdir(
    parents=True,
    exist_ok=True,
)

error_table.to_csv(
    results_dir / "isolation_forest_errors.csv",
    index=False,
)

disagreements.to_csv(
    results_dir / "model_disagreements.csv",
    index=False,
)

example_fp_segments = (
    analysis_table.loc[
        analysis_table["error_type"] == "FP",
        "segment",
    ]
    .head(3)
    .tolist()
)

example_fn_segments = (
    analysis_table.loc[
        analysis_table["error_type"] == "FN",
        "segment",
    ]
    .head(3)
    .tolist()
)
print("\nFP segments selected for inspection:")
print(example_fp_segments)

print("\nFN segments selected for inspection:")
print(example_fn_segments)

error_figures_dir = REPO_ROOT / "figures" / "isolation_forest_errors"


create_error_analysis_plots(
    data.test.samples,
    example_fp_segments,
    example_fn_segments,
    error_figures_dir,
)


print("\nError-analysis plots saved to:")
print(error_figures_dir)

plot_model_comparison(
    analysis_table,
    REPO_ROOT / "figures" / "statistical_vs_isolation_forest.png",
)
print("\nIsolation Forest errors by channel:")

channel_error_table = pd.crosstab(
    analysis_table["channel"],
    analysis_table["error_type"],
)

print(channel_error_table)
print("\nDisagreements by channel:")

channel_disagreement_table = pd.crosstab(
    analysis_table["channel"],
    analysis_table["prediction_relationship"],
)

print(channel_disagreement_table)
