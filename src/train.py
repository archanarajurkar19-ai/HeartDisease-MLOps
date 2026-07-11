"""
Model Training Script
Task 2 - Feature Engineering & Model Development
"""

import warnings


import joblib
import pandas as pd
import matplotlib.pyplot as plt
import mlflow.sklearn
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline

from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
)


from sklearn.metrics import ConfusionMatrixDisplay, RocCurveDisplay


warnings.filterwarnings("ignore")
# ====================================================
# MLflow Configuration
# ====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

mlflow.set_tracking_uri(f"sqlite:///{BASE_DIR}/mlflow.db")

mlflow.set_experiment("Heart Disease Prediction")
mlflow.sklearn.autolog(disable=True)
# ====================================================
# Paths
# ====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "heart_disease_cleaned.csv"

MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)
# ====================================================
# Load Dataset
# ====================================================

print("=" * 70)
print("LOADING DATASET")
print("=" * 70)

df = pd.read_csv(DATA_PATH)

print(df.head())

print("\nDataset Shape:", df.shape)

# ====================================================
# Features & Target
# ====================================================

X = df.drop("target", axis=1)
y = df["target"]

# ====================================================
# Feature Engineering
# ====================================================

continuous_features = ["age", "trestbps", "chol", "thalach", "oldpeak"]

categorical_features = ["sex", "cp", "fbs", "restecg", "exang", "slope", "ca", "thal"]

preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), continuous_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ]
)

# ====================================================
# Train Test Split
# ====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

print("\nTraining Samples :", X_train.shape)

print("Testing Samples :", X_test.shape)

# ====================================================
# Logistic Regression
# ====================================================

print("\n")
with mlflow.start_run(run_name="Logistic Regression"):
    print("=" * 70)
    print("LOGISTIC REGRESSION")
    print("=" * 70)

    lr_pipeline = Pipeline(
        [
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(max_iter=1000)),
        ]
    )

    # ====================================================
    # Hyperparameter Tuning - Logistic Regression
    # ====================================================
    lr_param_grid = {
        "classifier__C": [0.01, 0.1, 1, 10, 100],
        "classifier__solver": ["liblinear", "lbfgs"],
    }
    lr_grid = GridSearchCV(
        estimator=lr_pipeline,
        param_grid=lr_param_grid,
        cv=5,
        scoring="accuracy",
        n_jobs=-1,
    )

    lr_grid.fit(X_train, y_train)

    lr_pipeline = lr_grid.best_estimator_

    print("\nBest Logistic Regression Parameters:")
    print(lr_grid.best_params_)
    mlflow.log_params(lr_grid.best_params_)
    print("Best CV Score:", lr_grid.best_score_)

    lr_pred = lr_pipeline.predict(X_test)

    lr_prob = lr_pipeline.predict_proba(X_test)[:, 1]

    print(classification_report(y_test, lr_pred))

    lr_accuracy = accuracy_score(y_test, lr_pred)
    lr_precision = precision_score(y_test, lr_pred)
    lr_recall = recall_score(y_test, lr_pred)
    lr_f1 = f1_score(y_test, lr_pred)
    lr_auc = roc_auc_score(y_test, lr_prob)
    lr_cv = cross_val_score(lr_pipeline, X, y, cv=5, scoring="accuracy")
    mlflow.log_metric("Accuracy", lr_accuracy)
    mlflow.log_metric("Precision", lr_precision)
    mlflow.log_metric("Recall", lr_recall)
    mlflow.log_metric("F1 Score", lr_f1)
    mlflow.log_metric("ROC AUC", lr_auc)
    mlflow.log_metric("CV Accuracy", lr_cv.mean())
    print("Accuracy :", lr_accuracy)
    print("Precision :", lr_precision)
    print("Recall :", lr_recall)
    print("F1 Score :", lr_f1)
    print("ROC AUC :", lr_auc)
    print("\nCross Validation Accuracy")
    print(lr_cv)
    print("Mean CV Accuracy :", lr_cv.mean())
    # Save LR model to MLflow
    mlflow.sklearn.log_model(sk_model=lr_pipeline, name="logistic_regression")
    disp = ConfusionMatrixDisplay.from_predictions(y_test, lr_pred, cmap="Blues")
    plt.title("Logistic Regression Confusion Matrix")
    plt.savefig(REPORTS_DIR / "lr_confusion_matrix.png")
    plt.close()
    RocCurveDisplay.from_predictions(y_test, lr_prob)
    plt.title("ROC Curve - Logistic Regression")
    plt.savefig(REPORTS_DIR / "lr_roc_curve.png")
    plt.close()

    mlflow.log_artifact(REPORTS_DIR / "lr_roc_curve.png")
    mlflow.log_artifact(REPORTS_DIR / "lr_confusion_matrix.png")
    RocCurveDisplay.from_predictions(y_test, lr_prob)

    plt.title("ROC Curve - Logistic Regression")

    plt.savefig(REPORTS_DIR / "lr_roc_curve.png")

    plt.close()

    mlflow.log_artifact(REPORTS_DIR / "lr_roc_curve.png")


# ====================================================
# Random Forest
# ====================================================

print("\n")
print("=" * 70)
print("RANDOM FOREST")
print("=" * 70)

rf_pipeline = Pipeline(
    [
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(random_state=42)),
    ]
)

# ====================================================
# Hyperparameter Tuning - Random Forest
# ====================================================

rf_param_grid = {
    "classifier__n_estimators": [100, 200],
    "classifier__max_depth": [None, 5, 10],
    "classifier__min_samples_split": [2, 5],
}


with mlflow.start_run(run_name="Random Forest"):
    rf_grid = GridSearchCV(
        estimator=rf_pipeline,
        param_grid=rf_param_grid,
        cv=5,
        scoring="accuracy",
        n_jobs=-1,
    )
    rf_grid.fit(X_train, y_train)
    rf_pipeline = rf_grid.best_estimator_
    print("\nBest Random Forest Parameters:")
    print(rf_grid.best_params_)
    print("Best CV Score:", rf_grid.best_score_)
    rf_pred = rf_pipeline.predict(X_test)

    rf_prob = rf_pipeline.predict_proba(X_test)[:, 1]
    rf_cv = cross_val_score(rf_pipeline, X, y, cv=5, scoring="accuracy")
    print(classification_report(y_test, rf_pred))

    rf_accuracy = accuracy_score(y_test, rf_pred)
    rf_precision = precision_score(y_test, rf_pred)
    rf_recall = recall_score(y_test, rf_pred)
    rf_f1 = f1_score(y_test, rf_pred)
    rf_auc = roc_auc_score(y_test, rf_prob)

    mlflow.log_metric("Accuracy", rf_accuracy)
    mlflow.log_metric("Precision", rf_precision)
    mlflow.log_metric("Recall", rf_recall)
    mlflow.log_metric("F1 Score", rf_f1)
    mlflow.log_metric("ROC AUC", rf_auc)
    mlflow.log_metric("CV Accuracy", rf_cv.mean())

    print("\nCross Validation Accuracy")

    print(rf_cv)

    print("Mean CV Accuracy :", rf_cv.mean())
    mlflow.sklearn.log_model(sk_model=rf_pipeline, name="random_forest")
    disp = ConfusionMatrixDisplay.from_predictions(y_test, rf_pred, cmap="Greens")

    plt.title("Random Forest Confusion Matrix")

    plt.savefig(REPORTS_DIR / "rf_confusion_matrix.png")

    plt.close()

    mlflow.log_artifact(REPORTS_DIR / "rf_confusion_matrix.png")
    RocCurveDisplay.from_predictions(y_test, rf_prob)

    plt.title("ROC Curve - Random Forest")

    plt.savefig(REPORTS_DIR / "rf_roc_curve.png")

    plt.close()

    mlflow.log_artifact(REPORTS_DIR / "rf_roc_curve.png")
    # ====================================================
    # Save Model Comparison Results
    # ====================================================

    results = pd.DataFrame(
        {
            "Model": ["Logistic Regression", "Random Forest"],
            "Accuracy": [lr_accuracy, rf_accuracy],
            "Precision": [lr_precision, rf_precision],
            "Recall": [lr_recall, rf_recall],
            "F1 Score": [lr_f1, rf_f1],
            "ROC-AUC": [lr_auc, rf_auc],
            "Cross Validation Accuracy": [lr_cv.mean(), rf_cv.mean()],
        }
    )

    results.to_csv(REPORTS_DIR / "model_comparison.csv", index=False)
    mlflow.log_artifact(REPORTS_DIR / "model_comparison.csv")

# ====================================================
# Save Best Model
# ====================================================

if rf_cv.mean() > lr_cv.mean():

    best_model = rf_pipeline

    model_name = "random_forest.pkl"

    print("\nBest Model : Random Forest")

else:

    best_model = lr_pipeline
    model_name = "logistic_regression.pkl"
    print("\nBest Model : Logistic Regression")

joblib.dump(best_model, MODEL_DIR / model_name)

print(f"\nModel saved as {model_name}")

print("\nModel comparison saved to reports/model_comparison.csv")
print("\nTraining Completed Successfully")
