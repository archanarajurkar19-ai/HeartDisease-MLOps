from pathlib import Path
from ucimlrepo import fetch_ucirepo

# todo : to download the data
# python src/download_data.py

# Create folders
raw_data_dir = Path("data/raw")
raw_data_dir.mkdir(parents=True, exist_ok=True)

# Download dataset
heart_disease = fetch_ucirepo(id=45)

# Features and target
X = heart_disease.data.features
y = heart_disease.data.targets

# Combine into one dataframe
df = X.copy()
df["target"] = y

# Save locally
output_path = raw_data_dir / "heart_disease.csv"
df.to_csv(output_path, index=False)

print(f"Dataset saved to: {output_path}")
print(df.head())
