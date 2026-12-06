from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    matthews_corrcoef,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
)


def evaluate_anomaly_detector(y_true, y_pred, anomaly_scores):
    results = {
        "AUCPR": average_precision_score(y_true, anomaly_scores),
        "AUROC": roc_auc_score(y_true, anomaly_scores),
        "Accuracy": accuracy_score(y_true, y_pred),
        "F1": f1_score(y_true, y_pred, zero_division=0),
        "Precision": precision_score(y_true, y_pred, zero_division=0),
        "Recall": recall_score(y_true, y_pred, zero_division=0),
        "MCC": matthews_corrcoef(y_true, y_pred),
    }

    matrix = confusion_matrix(y_true, y_pred)

    return results, matrix
