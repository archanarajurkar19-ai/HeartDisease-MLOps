import pandas as pd
from pathlib import Path
from sklearn.impute import SimpleImputer

# Paths
RAW_DATA = Path("data/raw/heart_disease.csv")
PROCESSED_DATA = Path("data/processed/heart_disease_cleaned.csv")

# Create processed directory
PROCESSED_DATA.parent.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(RAW_DATA)

print("Dataset Shape:", df.shape)
print(df.head())

# -----------------------------
# Check missing values
# -----------------------------
print("\nMissing Values")
print(df.isnull().sum())

# -----------------------------
# Check duplicate rows
# -----------------------------
duplicates = df.duplicated().sum()
print("\nDuplicate Rows:", duplicates)

# Remove duplicates
df.drop_duplicates(inplace=True)

# -----------------------------
# Handle missing values
# -----------------------------
numerical_columns = df.columns

imputer = SimpleImputer(strategy="median")

df[numerical_columns] = imputer.fit_transform(df[numerical_columns])

# -----------------------------
# Convert target to binary
# -----------------------------
# Original target values:
# 0 = No disease
# 1,2,3,4 = Disease

df["target"] = df["target"].apply(lambda x: 0 if x == 0 else 1)

# -----------------------------
# Save cleaned dataset
# -----------------------------
df.to_csv(PROCESSED_DATA, index=False)

print("\nCleaned dataset saved to:", PROCESSED_DATA)

print(df.head())
