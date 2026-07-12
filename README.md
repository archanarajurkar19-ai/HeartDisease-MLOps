# Heart Disease Prediction – End-to-End MLOps Pipeline

## 📌 Project Overview

This project demonstrates a complete **Machine Learning Operations (MLOps)** workflow for predicting the likelihood of heart disease using patient clinical data.

The project covers the complete ML lifecycle, including:

- Data preprocessing
- Feature engineering
- Model training
- Hyperparameter tuning
- Experiment tracking with MLflow
- REST API development using FastAPI
- Docker containerization
- Kubernetes deployment (Minikube)
- Monitoring using Prometheus & Grafana
- Automated testing
- CI/CD using GitHub Actions

---

# 🧪 Running the Project

## Clone Repository

```bash
git clone https://github.com/<your-username>/HeartDisease-MLOps.git

cd HeartDisease-MLOps
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Data Preprocessing

```bash
python src/preprocessing.py
```

---

## Feature Engineering

```bash
python src/feature_engineering.py
```

---

## Train Model

```bash
python src/train.py
```

---

## Run FastAPI

```bash
uvicorn src.api:app --reload
```

Swagger UI:

```
http://localhost:8000/docs
```

---

# 🐳 Docker

Build Image

```bash
docker build -t heart-disease-api .
```

Run Container

```bash
docker run -p 8000:8000 heart-disease-api
```

---

# 🐳 Docker Compose

```bash
docker-compose up --build
```

---

# ☸️ Kubernetes Deployment

Apply Deployment

```bash
kubectl apply -f k8s/deployment.yaml
```

Apply Service

```bash
kubectl apply -f k8s/service.yaml
```

Check Pods

```bash
kubectl get pods
```

Check Services

```bash
kubectl get services
```

---

# 📊 MLflow

Start MLflow UI

```bash
mlflow ui
```

Open

```
http://localhost:5000
```


# 📈 Monitoring

## Prometheus

```
http://localhost:9090
```

## Grafana

```
http://localhost:3000
```

Example Metrics

- API Requests
- Request Duration
- Response Codes
- Throughput

---

# 🧪 Unit Testing

Run tests

```bash
pytest
```

Current Status

```
11 Passed
```

---


# 📌 API Endpoints

## Home

```
GET /
```

---

## Health

```
GET /health
```

---

## Prediction

```
POST /predict
```

Example Request

```json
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
  "thal": 3
}
```

Example Response

```json
{
  "prediction": 1,
  "prediction_label": "Heart Disease",
  "probability": 0.91
}
```

---

# 📚 Features Implemented

✅ Data Cleaning

✅ Feature Engineering

✅ Hyperparameter Tuning

✅ Model Evaluation

✅ MLflow Tracking

✅ FastAPI REST API

✅ Docker

✅ Docker Compose

✅ Kubernetes

✅ Prometheus

✅ Grafana

✅ Logging

✅ Unit Testing

✅ GitHub Actions CI/CD

---

# 👤 Author

**Archana Rajurkar**

GitHub:

https://github.com/archanarajurkar19-ai

---

# 📜 License

This project is developed for academic purposes as part of an MLOps assignment.
