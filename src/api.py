"""
FastAPI Application for Heart Disease Prediction
"""

from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel


# =====================================================
# Load Model
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "logistic_regression.pkl"

model = joblib.load(MODEL_PATH)


# =====================================================
# FastAPI App
# =====================================================

app = FastAPI(
    title="Heart Disease Prediction API",
    description="Predict heart disease using a trained ML model",
    version="1.0",
)


# =====================================================
# Input Schema
# =====================================================


class HeartData(BaseModel):

    age: float
    sex: int
    cp: int
    trestbps: float
    chol: float
    fbs: int
    restecg: int
    thalach: float
    exang: int
    oldpeak: float
    slope: int
    ca: float
    thal: float


# =====================================================
# Home Endpoint
# =====================================================


@app.get("/")
def home():

    return {"message": "Heart Disease Prediction API is running"}


# =====================================================
# Health Check
# =====================================================


@app.get("/health")
def health():

    return {"status": "Healthy"}


# =====================================================
# Prediction Endpoint
# =====================================================


@app.post("/predict")
def predict(data: HeartData):

    input_df = pd.DataFrame([data.model_dump()])

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    return {
        "prediction": int(prediction),
        "prediction_label": "Heart Disease" if prediction == 1 else "No Heart Disease",
        "probability": round(float(probability), 4),
    }
