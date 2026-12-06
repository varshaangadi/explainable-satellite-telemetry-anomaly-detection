"""Small runnable demonstration of the reusable OPSSAT-AD data pipeline.

Run from the repository root with the project environment:
    python notebooks/02_data_pipeline_demo.py

The source CSVs remain outside the repository. Override OPSSAT_AD_DATA_DIR if
they are stored elsewhere. The observed train flag mapping needs verification
against authoritative split documentation.
"""

import os
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.data.opssat_pipeline import label_counts, load_opssat_data  # noqa: E402
from src.models.statistical_baseline import StatisticalBaseline
from src.evaluation.metrics import evaluate_anomaly_detector
from src.evaluation.plots import create_evaluation_plots

data_dir = Path(
    os.environ.get(
        "OPSSAT_AD_DATA_DIR",
        str(Path.home() / "Desktop" / "SAT" / "OPSSAT-AD"),
    )
)
data = load_opssat_data(data_dir)

print(f"Data directory: {data_dir}")
print(f"Train fragment shape: {data.train.fragments.shape}")
print(f"Train sample shape: {data.train.samples.shape}")
print(f"Test fragment shape: {data.test.fragments.shape}")
print(f"Test sample shape: {data.test.samples.shape}")
print("Recorded anomaly counts by split and granularity:")
for split_name, counts in label_counts(data).items():
    print(
        f"  {split_name}: fragments={counts['fragments']}, samples={counts['samples']}"
    )
print("\nFragment columns:")
print(data.train.fragments.columns.tolist())

# ----------------------------
# Statistical baseline
# ----------------------------

model = StatisticalBaseline()

model.fit(data.train.fragments)

threshold = model.calibrate_threshold(data.train.fragments, quantile=0.99)
print("\nThreshold:")
print(threshold)

train_predictions = model.predict(data.train.fragments)

test_predictions = model.predict(data.test.fragments)

print("\nPredicted anomalies:")
print("Train:", train_predictions.sum())
print("Test:", test_predictions.sum())

train_scores = model.score(data.train.fragments)
test_scores = model.score(data.test.fragments)

print("\nStatistical baseline:")
print("Train scores:")
print(train_scores.describe())

print("\nTest scores:")
print(test_scores.describe())

y_test = data.test.fragments["anomaly"].to_numpy()

test_scores = model.score(data.test.fragments)
test_predictions = model.predict(data.test.fragments)

# ----------------------------
# Evaluation
# ----------------------------

results, matrix = evaluate_anomaly_detector(y_test, test_predictions, test_scores)
print("\nTest metrics:")

for name, value in results.items():
    print(f"{name}: {value:.4f}")

print("\nConfusion matrix:")
print(matrix)

figures_dir = REPO_ROOT / "figures"

create_evaluation_plots(
    y_test,
    test_scores,
    threshold,
    matrix,
    figures_dir,
)

print("\nEvaluation plots saved to:")
print(figures_dir)
