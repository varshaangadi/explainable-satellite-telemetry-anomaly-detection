from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    PrecisionRecallDisplay,
    RocCurveDisplay,
)


def plot_confusion_matrix(matrix, output_path):
    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=["Nominal", "Anomalous"],
    )

    display.plot()

    plt.title("Statistical Baseline - Confusion Matrix")
    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def plot_roc_curve(y_true, anomaly_scores, output_path):
    RocCurveDisplay.from_predictions(
        y_true,
        anomaly_scores,
    )

    plt.title("Statistical Baseline - ROC Curve")
    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def plot_precision_recall_curve(
    y_true,
    anomaly_scores,
    output_path,
):
    PrecisionRecallDisplay.from_predictions(
        y_true,
        anomaly_scores,
    )

    plt.title("Statistical Baseline - Precision-Recall Curve")

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def plot_score_distribution(
    y_true,
    anomaly_scores,
    threshold,
    output_path,
):
    y_true = np.asarray(y_true)
    anomaly_scores = np.asarray(anomaly_scores)

    nominal_scores = anomaly_scores[y_true == 0]
    anomalous_scores = anomaly_scores[y_true == 1]

    # Display limit only.
    # The underlying scores and evaluation remain unchanged.
    display_limit = np.quantile(anomaly_scores, 0.95)

    plt.figure(figsize=(8, 5))

    plt.hist(
        nominal_scores,
        bins=40,
        alpha=0.6,
        label="Nominal",
        range=(0, display_limit),
    )

    plt.hist(
        anomalous_scores,
        bins=40,
        alpha=0.6,
        label="Anomalous",
        range=(0, display_limit),
    )

    plt.axvline(
        threshold,
        linestyle="--",
        label=f"Threshold = {threshold:.2f}",
    )

    plt.xlim(0, display_limit)

    plt.xlabel("Anomaly Score")
    plt.ylabel("Number of Fragments")

    plt.title("Statistical Baseline - Test Score Distribution")

    plt.legend()
    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()


def create_evaluation_plots(
    y_true,
    anomaly_scores,
    threshold,
    matrix,
    output_dir,
):
    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    plot_confusion_matrix(
        matrix,
        output_dir / "statistical_confusion_matrix.png",
    )

    plot_roc_curve(
        y_true,
        anomaly_scores,
        output_dir / "statistical_roc_curve.png",
    )

    plot_precision_recall_curve(
        y_true,
        anomaly_scores,
        output_dir / "statistical_precision_recall_curve.png",
    )

    plot_score_distribution(
        y_true,
        anomaly_scores,
        threshold,
        output_dir / "statistical_score_distribution.png",
    )
