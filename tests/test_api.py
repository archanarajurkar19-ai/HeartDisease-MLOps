from pathlib import Path
import sys
from fastapi.testclient import TestClient
from src.api import app

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))


client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["message"] == "Heart Disease Prediction API is running"


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "Healthy"


def test_prediction():

    sample = {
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

    response = client.post("/predict", json=sample)

    assert response.status_code == 200

    prediction = response.json()

    assert "prediction" in prediction
    assert "prediction_label" in prediction
    assert "probability" in prediction

    assert prediction["prediction"] in [0, 1]

    assert 0 <= prediction["probability"] <= 1
