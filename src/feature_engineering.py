"""
Feature Engineering Module
"""

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

from config import PROCESSED_DATA, MODELS_DIR

# -----------------------------
# Load dataset
# -----------------------------

df = pd.read_csv(PROCESSED_DATA)

# -----------------------------
# Features & Target
# -----------------------------

X = df.drop("target", axis=1)
y = df["target"]

# -----------------------------
# Numerical Features
# -----------------------------

numeric_features = X.columns.tolist()

# -----------------------------
# Preprocessing Pipeline
# -----------------------------

preprocessor = ColumnTransformer(
    transformers=[("num", StandardScaler(), numeric_features)]
)

# -----------------------------
# Train Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# -----------------------------
# Fit Transformer
# -----------------------------

X_train = preprocessor.fit_transform(X_train)

X_test = preprocessor.transform(X_test)

# -----------------------------
# Save Pipeline
# -----------------------------

joblib.dump(preprocessor, MODELS_DIR / "preprocessor.pkl")

print("Feature Engineering Completed")
print("Training Samples :", X_train.shape)
print("Testing Samples :", X_test.shape)
