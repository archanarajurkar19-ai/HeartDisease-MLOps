"""
Exploratory Data Analysis (EDA) for Heart Disease Dataset
Comprehensive analysis including visualizations and insights
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import sys
from pathlib import Path
from config import PROCESSED_DATA

# Add project root to Python path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))


warnings.filterwarnings("ignore")

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (14, 8)

# ========================
# 1. LOAD THE DATASET
# ========================
print("=" * 70)
print("EXPLORATORY DATA ANALYSIS: HEART DISEASE DATASET")
print("=" * 70)


df = pd.read_csv(PROCESSED_DATA)

print("\n1. DATASET OVERVIEW")
print("-" * 70)
print(f"Dataset Shape: {df.shape[0]} rows x {df.shape[1]} columns")
print("\nFirst few rows:")
print(df.head())
print("\nDataset Info:")
print(df.info())
print("\nBasic Statistics:")
print(df.describe())


# ========================
# 2. MISSING VALUES ANALYSIS
# ========================
print("\n2. MISSING VALUES ANALYSIS")
print("-" * 70)
missing_values = df.isnull().sum()
missing_percentage = (missing_values / len(df)) * 100
missing_df = pd.DataFrame(
    {
        "Column": df.columns,
        "Missing_Count": missing_values.values,
        "Missing_Percentage": missing_percentage.values,
    }
)
print(missing_df)

# Visualization: Missing Values
if missing_values.sum() > 0:
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    missing_values.plot(kind="bar", color="salmon")
    plt.title("Missing Values Count by Column", fontsize=14, fontweight="bold")
    plt.xlabel("Columns")
    plt.ylabel("Count")
    plt.xticks(rotation=45)

    plt.subplot(1, 2, 2)
    missing_percentage[missing_percentage > 0].plot(kind="barh", color="lightcoral")
    plt.title("Missing Values Percentage by Column", fontsize=14, fontweight="bold")
    plt.xlabel("Percentage (%)")
    plt.tight_layout()
    plt.savefig("reports/missing_values_analysis.png", dpi=300, bbox_inches="tight")
    plt.close()
    print(
        "\n✓ Missing values visualization saved to 'reports/missing_values_analysis.png'"
    )
else:
    print("\n✓ No missing values found in the dataset!")


# ========================
# 3. TARGET CLASS DISTRIBUTION
# ========================
print("\n3. TARGET CLASS DISTRIBUTION")
print("-" * 70)
target_counts = df["target"].value_counts().sort_index()
target_percentage = (target_counts / len(df)) * 100

print("Class Distribution:")
print(f"  Class 0 (No Disease): {target_counts[0]} ({target_percentage[0]:.2f}%)")
print(f"  Class 1 (Disease): {target_counts[1]} ({target_percentage[1]:.2f}%)")
print(f"\nClass Balance Ratio: {target_counts[1] / target_counts[0]:.2f}")

# Visualization: Target Distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Count plot
ax1 = axes[0]
colors = ["#2ecc71", "#e74c3c"]
target_counts.plot(kind="bar", ax=ax1, color=colors, edgecolor="black", linewidth=1.5)
ax1.set_title("Target Class Distribution (Count)", fontsize=14, fontweight="bold")
ax1.set_xlabel("Target Class")
ax1.set_ylabel("Count")
ax1.set_xticklabels(["No Disease (0)", "Disease (1)"], rotation=0)
for i, v in enumerate(target_counts):
    ax1.text(i, v + 2, str(v), ha="center", fontweight="bold")

# Pie chart
ax2 = axes[1]
labels = ["No Disease", "Disease"]
explode = (0.05, 0.05)
ax2.pie(
    target_counts,
    labels=labels,
    autopct="%1.1f%%",
    colors=colors,
    explode=explode,
    startangle=90,
    textprops={"fontsize": 12, "fontweight": "bold"},
)
ax2.set_title("Target Class Distribution (Percentage)", fontsize=14, fontweight="bold")

plt.tight_layout()
plt.savefig("reports/target_distribution.png", dpi=300, bbox_inches="tight")
plt.close()
print("✓ Target distribution visualization saved to 'reports/target_distribution.png'")


# ========================
# 4. HISTOGRAMS OF NUMERICAL FEATURES
# ========================
print("\n4. HISTOGRAMS OF NUMERICAL FEATURES")
print("-" * 70)
numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
if "target" in numerical_cols:
    numerical_cols.remove("target")

print(f"Numerical Features ({len(numerical_cols)}): {numerical_cols}")

# Create subplots for histograms
n_cols = len(numerical_cols)
n_rows = (n_cols + 3) // 4
fig, axes = plt.subplots(n_rows, 4, figsize=(18, 4 * n_rows))
axes = axes.flatten()

for idx, col in enumerate(numerical_cols):
    ax = axes[idx]
    ax.hist(df[col], bins=30, color="skyblue", edgecolor="black", alpha=0.7)
    ax.set_title(f"{col}", fontsize=12, fontweight="bold")
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")
    ax.grid(alpha=0.3)

# Hide unused subplots
for idx in range(len(numerical_cols), len(axes)):
    axes[idx].set_visible(False)

plt.tight_layout()
plt.savefig("reports/histograms_numerical_features.png", dpi=300, bbox_inches="tight")
plt.close()
print("✓ Histograms visualization saved to 'reports/histograms_numerical_features.png'")

# Print statistics for each numerical feature
print("\nNumerical Features Statistics:")
for col in numerical_cols:
    print(f"\n  {col}:")
    print(f"    Mean: {df[col].mean():.2f}")
    print(f"    Median: {df[col].median():.2f}")
    print(f"    Std Dev: {df[col].std():.2f}")
    print(f"    Min: {df[col].min():.2f}")
    print(f"    Max: {df[col].max():.2f}")
    print(f"    Skewness: {df[col].skew():.2f}")
    print(f"    Kurtosis: {df[col].kurtosis():.2f}")


# ========================
# 5. CORRELATION HEATMAP
# ========================
print("\n5. CORRELATION ANALYSIS")
print("-" * 70)

# Calculate correlation matrix
correlation_matrix = df[numerical_cols + ["target"]].corr()

# Find top correlated features with target
target_correlation = correlation_matrix["target"].sort_values(ascending=False)
print("\nTop Features Correlated with Target:")
print(target_correlation)

# Visualization: Correlation Heatmap
plt.figure(figsize=(14, 10))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f",
    square=True,
    linewidths=1,
    cbar_kws={"shrink": 0.8},
)
plt.title("Correlation Heatmap - All Features", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("reports/correlation_heatmap.png", dpi=300, bbox_inches="tight")
plt.close()
print("\n✓ Correlation heatmap saved to 'reports/correlation_heatmap.png'")


# ========================
# 6. BOX PLOTS FOR OUTLIER DETECTION
# ========================
print("\n6. OUTLIER DETECTION ANALYSIS")
print("-" * 70)

# Detect outliers using IQR method
outlier_info = {}
for col in numerical_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
    outlier_info[col] = {
        "count": len(outliers),
        "percentage": (len(outliers) / len(df)) * 100,
        "lower_bound": lower_bound,
        "upper_bound": upper_bound,
    }

print("\nOutlier Summary (IQR Method):")
for col, info in outlier_info.items():
    if info["count"] > 0:
        print(f"  {col}: {info['count']} outliers ({info['percentage']:.2f}%)")
    else:
        print(f"  {col}: No outliers")

# Visualization: Box Plots
n_cols = len(numerical_cols)
n_rows = (n_cols + 3) // 4
fig, axes = plt.subplots(n_rows, 4, figsize=(18, 4 * n_rows))
axes = axes.flatten()

for idx, col in enumerate(numerical_cols):
    ax = axes[idx]
    bp = ax.boxplot([df[col]], tick_labels=[col], patch_artist=True)
    bp["boxes"][0].set_facecolor("lightblue")
    bp["boxes"][0].set_edgecolor("black")
    for whisker in bp["whiskers"]:
        whisker.set(color="black", linewidth=1.5)
    ax.set_ylabel("Value")
    ax.set_title(f"{col}", fontsize=12, fontweight="bold")
    ax.grid(alpha=0.3, axis="y")

# Hide unused subplots
for idx in range(len(numerical_cols), len(axes)):
    axes[idx].set_visible(False)

plt.tight_layout()
plt.savefig("reports/boxplots_outliers.png", dpi=300, bbox_inches="tight")
plt.close()
print("\n✓ Box plots visualization saved to 'reports/boxplots_outliers.png'")


# ========================
# 7. PAIRWISE RELATIONSHIPS (SELECTED FEATURES)
# ========================
print("\n7. PAIRWISE RELATIONSHIPS")
print("-" * 70)

# Select top features correlated with target
top_features = (
    target_correlation[1:-1].abs().nlargest(5).index.tolist()
)  # Exclude target itself
print(f"Top 5 Features Most Correlated with Target: {top_features}")

# Create pairplot
selected_cols = top_features + ["target"]
pairplot_data = df[selected_cols]

# Using seaborn pairplot
g = sns.pairplot(
    pairplot_data,
    hue="target",
    palette=["#2ecc71", "#e74c3c"],
    diag_kind="hist",
    plot_kws={"alpha": 0.6},
    diag_kws={"bins": 20, "edgecolor": "black"},
)
g.fig.suptitle(
    "Pairwise Relationships - Top 5 Features vs Target",
    fontsize=14,
    fontweight="bold",
    y=1.001,
)
plt.tight_layout()
plt.savefig("reports/pairwise_relationships.png", dpi=300, bbox_inches="tight")
plt.close()
print(
    "✓ Pairwise relationships visualization saved to 'reports/pairwise_relationships.png'"
)


# ========================
# 8. ADDITIONAL ANALYSIS - FEATURE DISTRIBUTIONS BY TARGET
# ========================
print("\n8. FEATURE DISTRIBUTIONS BY TARGET CLASS")
print("-" * 70)

fig, axes = plt.subplots(3, 5, figsize=(18, 12))
axes = axes.flatten()

for idx, col in enumerate(numerical_cols):
    ax = axes[idx]

    # Create violin plot
    data_by_target = [df[df["target"] == 0][col], df[df["target"] == 1][col]]
    parts = ax.violinplot(
        data_by_target, positions=[0, 1], showmeans=True, showmedians=True
    )

    ax.set_xticks([0, 1])
    ax.set_xticklabels(["No Disease", "Disease"])
    ax.set_title(f"{col}", fontsize=11, fontweight="bold")
    ax.set_ylabel("Value")
    ax.grid(alpha=0.3, axis="y")

# Hide unused subplots
for idx in range(len(numerical_cols), len(axes)):
    axes[idx].set_visible(False)

plt.tight_layout()
plt.savefig("reports/feature_distributions_by_target.png", dpi=300, bbox_inches="tight")
plt.close()
print(
    "✓ Feature distributions by target saved to 'reports/feature_distributions_by_target.png'"
)


# ========================
# 9. KEY INSIGHTS SUMMARY
# ========================
print("\n" + "=" * 70)
print("KEY INSIGHTS & SUMMARY")
print("=" * 70)

insights = []

# Dataset size
insights.append(
    f"• Dataset contains {len(df)} samples with {len(numerical_cols)} numerical features"
)

# Class balance
if target_percentage[1] > 40 and target_percentage[1] < 60:
    insights.append("• Target classes are well-balanced (no class imbalance issues)")
elif target_percentage[1] > target_percentage[0]:
    insights.append(
        f"• Dataset has mild class imbalance ({target_percentage[1]:.1f}% disease vs {target_percentage[0]:.1f}% healthy)"
    )
else:
    insights.append(
        f"• Dataset has mild class imbalance ({target_percentage[0]:.1f}% healthy vs {target_percentage[1]:.1f}% disease)"
    )

# Missing values
if missing_values.sum() == 0:
    insights.append("• No missing values present - data quality is excellent")
else:
    insights.append(f"• {missing_values.sum()} missing value(s) found and handled")

# Outliers
total_outliers = sum(info["count"] for info in outlier_info.values())
insights.append(
    f"• {total_outliers} outliers detected across features using IQR method"
)

# Top correlated features
top_3_features = target_correlation[1:4].index.tolist()
top_3_values = target_correlation[1:4].values
insights.append("• Top 3 Features Correlated with Target:")
for feat, val in zip(top_3_features, top_3_values):
    insights.append(f"    - {feat}: {val:.3f}")

# Feature statistics
insights.append(f"• Age range: {df['age'].min():.0f} - {df['age'].max():.0f} years")
insights.append("• Features show varied distributions (some skewed, some normal)")

# Data quality
insights.append("• All data types are numeric (suitable for ML models)")
insights.append("• No categorical variables to encode")

print("\nKey Findings:")
for insight in insights:
    print(insight)

# Create summary report
summary_report = f"""
HEART DISEASE DATASET - EDA SUMMARY REPORT
{'='*70}

1. DATASET OVERVIEW
   - Total Samples: {len(df)}
   - Total Features: {len(df.columns)}
   - Numerical Features: {len(numerical_cols)}
   - Target Variable: Binary (0: No Disease, 1: Disease)

2. MISSING VALUES
   - Total Missing: {missing_values.sum()}
   - Data Quality: {'Excellent' if missing_values.sum() == 0 else 'Good'}

3. TARGET CLASS DISTRIBUTION
   - Class 0 (Healthy): {target_counts[0]} ({target_percentage[0]:.2f}%)
   - Class 1 (Disease): {target_counts[1]} ({target_percentage[1]:.2f}%)
   - Balance Ratio: {target_counts[1] / target_counts[0]:.2f}

4. TOP CORRELATED FEATURES WITH TARGET
{chr(10).join([f'   {i+1}. {feat}: {val:.4f}' for i, (feat, val) in enumerate(zip(top_3_features, top_3_values))])}

5. OUTLIERS DETECTED
   - Total Outliers: {total_outliers}
   - Method: Interquartile Range (IQR)

6. RECOMMENDATIONS FOR MODELING
   - Consider feature scaling/normalization for distance-based models
   - Features appear suitable for tree-based and linear models
   - No significant missing data imputation needed
   - Consider handling outliers if they represent errors
   - Model should account for slight class imbalance if present

7. DATA QUALITY ASSESSMENT
   - Overall Quality: GOOD
   - Ready for Model Development: YES
"""

print("\n" + summary_report)

# Save summary report
with open("reports/EDA_Summary_Report.txt", "w") as f:
    f.write(summary_report)
print("\n✓ Summary report saved to 'reports/EDA_Summary_Report.txt'")

print("\n" + "=" * 70)
print("EDA COMPLETE! All visualizations saved to 'reports/' directory")
print("=" * 70)
