"""
Unit Tests for Data Preprocessing
"""

import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "heart_disease_cleaned.csv"


def test_dataset_exists():

    assert DATA_PATH.exists()


def test_dataset_not_empty():

    df = pd.read_csv(DATA_PATH)

    assert len(df) > 0


def test_no_missing_values():

    df = pd.read_csv(DATA_PATH)

    assert df.isnull().sum().sum() == 0


def test_target_column_exists():

    df = pd.read_csv(DATA_PATH)

    assert "target" in df.columns


def test_target_binary():

    df = pd.read_csv(DATA_PATH)

    values = set(df["target"].unique())

    assert values.issubset({0, 1})
