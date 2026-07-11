from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

RAW_DATA = DATA_DIR / "raw" / "heart_disease.csv"

PROCESSED_DATA = DATA_DIR / "processed" / "heart_disease_cleaned.csv"

REPORTS_DIR = BASE_DIR / "reports"

FIGURES_DIR = REPORTS_DIR / "figures"

MODELS_DIR = BASE_DIR / "models"

REPORTS_DIR.mkdir(exist_ok=True)

FIGURES_DIR.mkdir(exist_ok=True)

MODELS_DIR.mkdir(exist_ok=True)
