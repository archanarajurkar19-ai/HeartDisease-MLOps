"""
Model Training Script
Task 2 - Feature Engineering & Model Development
"""

import warnings


import joblib
import pandas as pd
import mlflow.sklearn
from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

from sklearn.model_selection import train_test_split


from sklearn.metrics import (
    classification_report,
)


from src.trainer import (
    train_logistic_regression,
    train_random_forest,
    select_best_model,
)
from src.evaluate import evaluate_model
from src.evaluate import save_model_comparison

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

    lr_results = train_logistic_regression(
        preprocessor,
        X_train,
        y_train,
        X,
        y,
    )

    lr_pipeline = lr_results["model"]
    lr_grid = lr_results["grid"]
    lr_cv = lr_results["cv_scores"]

    print("\nBest Logistic Regression Parameters:")
    print(lr_grid.best_params_)
    mlflow.log_params(lr_grid.best_params_)
    print("Best CV Score:", lr_grid.best_score_)

    lr_pred = lr_pipeline.predict(X_test)

    lr_prob = lr_pipeline.predict_proba(X_test)[:, 1]

    print(classification_report(y_test, lr_pred))

    lr_metrics = evaluate_model(
        model=lr_pipeline,
        X_test=X_test,
        y_test=y_test,
        model_name="logistic_regression",
    )


# ====================================================
# Random Forest
# ====================================================
print("\n")
print("=" * 70)
print("RANDOM FOREST")
print("=" * 70)

with mlflow.start_run(run_name="Random Forest"):
    rf_results = train_random_forest(
        preprocessor,
        X_train,
        y_train,
        X,
        y,
    )

    rf_pipeline = rf_results["model"]
    rf_grid = rf_results["grid"]
    rf_cv = rf_results["cv_scores"]
    print("\nBest Random Forest Parameters:")
    print(rf_grid.best_params_)
    print("Best CV Score:", rf_grid.best_score_)
    rf_pred = rf_pipeline.predict(X_test)

    rf_prob = rf_pipeline.predict_proba(X_test)[:, 1]
    print(classification_report(y_test, rf_pred))

    rf_metrics = evaluate_model(
        model=rf_pipeline,
        X_test=X_test,
        y_test=y_test,
        model_name="random_forest",
    )
    # ====================================================
    # Save Model Comparison Results
    # ====================================================

    save_model_comparison(
        logistic_metrics=lr_metrics,
        random_forest_metrics=rf_metrics,
        logistic_cv=lr_cv,
        random_forest_cv=rf_cv,
    )

# ====================================================
# Save Best Model
# ====================================================

best_model, model_name = select_best_model(
    lr_cv,
    rf_cv,
    lr_pipeline,
    rf_pipeline,
)

joblib.dump(best_model, MODEL_DIR / f"{model_name}.pkl")

print(f"\nBest Model: {model_name}")
print("\nModel comparison saved to reports/model_comparison.csv")
print("\nTraining Completed Successfully")
