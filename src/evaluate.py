"""
Evaluation utilities
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    ConfusionMatrixDisplay,
    RocCurveDisplay,
)

import mlflow


REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


def evaluate_model(
    model,
    X_test,
    y_test,
    model_name,
):
    """
    Evaluate trained model and log metrics/artifacts.
    """

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions)
    recall = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)
    roc_auc = roc_auc_score(y_test, probabilities)

    print(classification_report(y_test, predictions))

    print(f"Accuracy : {accuracy:.4f}")
    print(f"Precision : {precision:.4f}")
    print(f"Recall : {recall:.4f}")
    print(f"F1 Score : {f1:.4f}")
    print(f"ROC AUC : {roc_auc:.4f}")

    mlflow.log_metric("Accuracy", accuracy)
    mlflow.log_metric("Precision", precision)
    mlflow.log_metric("Recall", recall)
    mlflow.log_metric("F1 Score", f1)
    mlflow.log_metric("ROC AUC", roc_auc)

    # ----------------------------
    # Confusion Matrix
    # ----------------------------

    ConfusionMatrixDisplay.from_predictions(
        y_test,
        predictions,
    )

    plt.title(f"{model_name} Confusion Matrix")

    cm_path = REPORTS_DIR / f"{model_name}_confusion_matrix.png"

    plt.savefig(cm_path)

    plt.close()

    mlflow.log_artifact(cm_path)

    # ----------------------------
    # ROC Curve
    # ----------------------------

    RocCurveDisplay.from_predictions(
        y_test,
        probabilities,
    )

    plt.title(f"{model_name} ROC Curve")

    roc_path = REPORTS_DIR / f"{model_name}_roc_curve.png"

    plt.savefig(roc_path)

    plt.close()

    mlflow.log_artifact(roc_path)

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "roc_auc": roc_auc,
    }


def save_model_comparison(
    logistic_metrics,
    random_forest_metrics,
    logistic_cv,
    random_forest_cv,
):
    """
    Save comparison table.
    """

    comparison = pd.DataFrame(
        {
            "Model": [
                "Logistic Regression",
                "Random Forest",
            ],
            "Accuracy": [
                logistic_metrics["accuracy"],
                random_forest_metrics["accuracy"],
            ],
            "Precision": [
                logistic_metrics["precision"],
                random_forest_metrics["precision"],
            ],
            "Recall": [
                logistic_metrics["recall"],
                random_forest_metrics["recall"],
            ],
            "F1 Score": [
                logistic_metrics["f1"],
                random_forest_metrics["f1"],
            ],
            "ROC AUC": [
                logistic_metrics["roc_auc"],
                random_forest_metrics["roc_auc"],
            ],
            "CV Accuracy": [
                logistic_cv.mean(),
                random_forest_cv.mean(),
            ],
        }
    )

    csv_path = REPORTS_DIR / "model_comparison.csv"

    comparison.to_csv(
        csv_path,
        index=False,
    )

    mlflow.log_artifact(csv_path)

    return comparison
