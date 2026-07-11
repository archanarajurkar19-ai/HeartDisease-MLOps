"""
Unit Tests for Trained Model
"""

from pathlib import Path

import joblib
import pandas as pd
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "logistic_regression.pkl"


def test_model_exists():

    assert MODEL_PATH.exists()


def test_model_load():

    model = joblib.load(MODEL_PATH)

    assert model is not None


def test_model_prediction():

    model = joblib.load(MODEL_PATH)

    sample = pd.DataFrame(
        [
            {
                "age": 63,
                "sex": 1,
                "cp": 3,
                "trestbps": 145,
                "chol": 233,
                "fbs": 1,
                "restecg": 0,
                "thalach": 150,
                "exang": 0,
                "oldpeak": 2.3,
                "slope": 2,
                "ca": 0,
                "thal": 3,
            }
        ]
    )

    prediction = model.predict(sample)

    assert prediction[0] in [0, 1]
