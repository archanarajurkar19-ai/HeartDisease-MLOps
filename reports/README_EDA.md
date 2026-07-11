# Heart Disease Dataset - Exploratory Data Analysis (EDA)

## 📋 Overview

This document provides a comprehensive Exploratory Data Analysis of the Heart Disease dataset. The analysis includes dataset overview, missing values analysis, target distribution, feature distributions, correlation analysis, outlier detection, and actionable insights for model development.

---

## 📊 Executive Summary

| Metric | Value |
|--------|-------|
| **Total Samples** | 303 |
| **Total Features** | 14 |
| **Numerical Features** | 13 |
| **Missing Values** | 0 |
| **Data Quality** | Excellent ✓ |
| **Target Classes** | 2 (Binary Classification) |
| **Class Balance** | Well-balanced (54% vs 46%) |
| **Status** | Ready for Model Development ✓ |

---

## 1. 📊 Dataset Overview

### Basic Information
- **Shape:** 303 rows × 14 columns
- **Data Type:** All numerical (13 float64, 1 int64)
- **Memory Usage:** ~33.3 KB

### Feature Description

| Feature | Type | Range | Description |
|---------|------|-------|-------------|
| **age** | Numerical | 29-77 | Patient age in years |
| **sex** | Binary | 0,1 | Gender (0=Female, 1=Male) |
| **cp** | Categorical | 1-4 | Chest pain type |
| **trestbps** | Numerical | 94-200 | Resting blood pressure (mmHg) |
| **chol** | Numerical | 126-564 | Serum cholesterol (mg/dl) |
| **fbs** | Binary | 0,1 | Fasting blood sugar > 120 mg/dl |
| **restecg** | Categorical | 0-2 | Resting electrocardiographic results |
| **thalach** | Numerical | 71-202 | Maximum heart rate achieved (bpm) |
| **exang** | Binary | 0,1 | Exercise induced angina |
| **oldpeak** | Numerical | 0-6.2 | ST depression induced by exercise |
| **slope** | Categorical | 1-3 | Slope of the ST segment |
| **ca** | Categorical | 0-3 | Number of major vessels (0-3) |
| **thal** | Categorical | 3-7 | Thalassemia |
| **target** | Binary | 0,1 | Presence of heart disease (0=No, 1=Yes) |

---

## 2. ✅ Missing Values Analysis

### Key Findings
- **Total Missing Values:** 0
- **Data Quality Score:** Excellent
- **Status:** ✓ No missing value handling required

### Assessment
The dataset has **excellent data quality** with no missing values across any feature. This indicates:
- Thorough data preprocessing
- Complete record collection
- Ready-to-use data for model development
- No need for imputation strategies

---

## 3. 🎯 Target Class Distribution

### Distribution Statistics
| Class | Count | Percentage |
|-------|-------|-----------|
| **Class 0 (No Disease)** | 164 | 54.13% |
| **Class 1 (Disease)** | 139 | 45.87% |
| **Class Ratio** | 0.85 | - |

### Analysis
- **Balance Status:** ✓ Well-balanced classes
- **Imbalance Ratio:** 0.85 (nearly 1:1)
- **Class Imbalance Handling:** Not required
- **Recommended Approach:** Standard train-test split acceptable

---

## 4. 📈 Numerical Features Analysis

### Distribution Characteristics

#### Continuous Features

**Age Distribution:**
- Mean: 54.44 years | Median: 56.00 years
- Std Dev: 9.04 | Range: 29-77 years
- Skewness: -0.21 (approximately normal)
- **Pattern:** Bell-shaped, slightly left-skewed

**Blood Pressure (trestbps):**
- Mean: 131.69 mmHg | Median: 130.00 mmHg
- Std Dev: 17.60 | Range: 94-200 mmHg
- Skewness: 0.71 (slightly right-skewed)
- **Pattern:** Generally normal with some high outliers

**Cholesterol (chol):**
- Mean: 246.69 mg/dl | Median: 241.00 mg/dl
- Std Dev: 51.78 | Range: 126-564 mg/dl
- Skewness: 1.14 (right-skewed)
- **Pattern:** Normal base with extreme outliers (up to 564)

**Heart Rate (thalach):**
- Mean: 149.61 bpm | Median: 153.00 bpm
- Std Dev: 22.88 | Range: 71-202 bpm
- Skewness: -0.54 (slightly left-skewed)
- **Pattern:** Approximately normal distribution

**ST Depression (oldpeak):**
- Mean: 1.04 | Median: 0.80
- Std Dev: 1.16 | Range: 0-6.20
- Skewness: 1.27 (right-skewed)
- **Pattern:** Positively skewed with peak at 0

#### Categorical/Binary Features

**Sex Distribution:**
- Mean: 0.68 (68% Male, 32% Female)
- Highly skewed toward males

**Exercise Angina (exang):**
- Mean: 0.33 (33% with exercise-induced angina)

**Fasting Blood Sugar (fbs):**
- Mean: 0.15 (15% with high fasting blood sugar)

---

## 5. 🔗 Correlation Analysis

### Top Features Correlated with Target

#### Positive Correlations (Higher value → More disease risk)

| Rank | Feature | Correlation | Interpretation |
|------|---------|-------------|----------------|
| 1 | **thal** | 0.522 | Strong - Type of thalassemia is strong predictor |
| 2 | **ca** | 0.460 | Moderate - Number of vessels is strong indicator |
| 3 | **exang** | 0.432 | Moderate - Exercise-induced angina indicates disease |
| 4 | **oldpeak** | 0.425 | Moderate - ST depression indicates disease |
| 5 | **cp** | 0.414 | Moderate - Chest pain type is indicator |
| 6 | **slope** | 0.339 | Weak-Moderate - ST segment slope matters |

#### Negative Correlation (Higher value → Lower disease risk)

| Feature | Correlation | Interpretation |
|---------|-------------|----------------|
| **thalach** | -0.417 | Higher max heart rate associated with lower disease risk |

### Feature Relationships
- **Strongest Predictor:** thal (0.522 correlation)
- **Second Strongest:** ca (0.460 correlation)
- **No Strong Multicollinearity:** Largest inter-feature correlation is 0.79, acceptable for most models

---

## 6. 🔍 Outlier Detection Analysis

### Method: Interquartile Range (IQR)
- **Threshold:** Q3 + 1.5 × IQR (upper), Q1 - 1.5 × IQR (lower)
- **Total Outliers Detected:** 108 across all features

### Outlier Summary by Feature

| Feature | Count | Percentage | Type | Assessment |
|---------|-------|-----------|------|------------|
| fbs | 45 | 14.85% | Categorical | Valid medical values |
| cp | 23 | 7.59% | Categorical | Valid medical values |
| ca | 20 | 6.60% | Categorical | Valid medical values |
| trestbps | 9 | 2.97% | Continuous | Check for extreme values |
| chol | 5 | 1.65% | Continuous | Some high cholesterol cases |
| oldpeak | 5 | 1.65% | Continuous | High ST depression |
| thalach | 1 | 0.33% | Continuous | Minimal outliers |

### Recommendations
- **Action:** RETAIN most outliers as they represent real medical conditions
- **Reason:** Medical datasets often have legitimate extreme values
- **Exception:** Review extreme cholesterol (564 mg/dl) for data entry errors
- **Alternative:** Use robust scaling methods that are less sensitive to outliers

---

## 7. 📊 Pairwise Relationships

### Top 5 Features Selected for Analysis
1. **thal** (Thalassemia type)
2. **ca** (Number of major vessels)
3. **exang** (Exercise-induced angina)
4. **oldpeak** (ST depression)
5. **cp** (Chest pain type)

### Key Observations
- **Clear Separation:** Distinct clusters between healthy and diseased patients
- **Multi-dimensional Predictors:** No single feature perfectly separates classes
- **Overlapping Regions:** Requires ensemble or complex decision boundaries
- **Pattern Consistency:** Similar separation patterns across multiple feature combinations

---

## 8. 📉 Feature Distributions by Target Class

### Violin Plot Analysis
Shows distribution differences between healthy (Class 0) and diseased (Class 1) patients:

**Features with Clear Differences:**
- **thal:** Distinct distributions between classes
- **ca:** Obvious higher values in disease cases
- **exang:** Clear binary separation
- **oldpeak:** Higher values in disease patients
- **cp:** Different distributions by class

**Features with Overlap:**
- **age:** Some overlap, both classes span similar range
- **thalach:** Overlapping distributions
- **sex:** Binary variable with distributions in both classes

---

## 9. 💡 Key Insights

### Data Quality Insights
1. ✓ **Complete Dataset:** Zero missing values across all 303 samples
2. ✓ **Well-Balanced:** Target classes are nearly equally distributed
3. ✓ **Good Format:** All numerical data, no encoding needed
4. ⚠ **Outliers Present:** 108 outliers detected but mostly valid medical data

### Feature Insights
1. **thal** is the strongest single predictor (r=0.522)
2. **Multiple Indicators:** 5 features with moderate correlation suggest ensemble approach
3. **Negative Correlation:** Higher max heart rate associated with lower disease risk
4. **Categorical Features:** 7 categorical/ordinal features require appropriate handling

### Statistical Insights
1. **Age:** Approximately normal, centered at 54-56 years
2. **Blood Pressure:** Normal distribution with some extreme values
3. **Cholesterol:** Right-skewed with notable extreme outliers
4. **Heart Rate:** Approximately normal, centered at 150 bpm

### Distribution Insights
1. **Skewness:** Some features show notable skewness (chol, oldpeak, fbs)
2. **Kurtosis:** Some features show high kurtosis indicating heavy tails
3. **Bimodal Patterns:** Some features suggest underlying groupings

---

## 10. 📋 Recommendations for Modeling

### Feature Engineering
- [ ] Apply standardization/normalization for distance-based models
- [ ] Feature scaling beneficial for neural networks and linear models
- [ ] Consider polynomial features for capturing non-linear relationships
- [ ] Focus on top 5 correlated features for baseline model
- [ ] Create interaction features between top predictors
- [ ] Consider one-hot encoding if needed for categorical features

### Model Selection
**Recommended Models:**
1. **Tree-based Models:** ✓ Excellent choice
   - Random Forest (handles feature scale differences)
   - Gradient Boosting (XGBoost, LightGBM)
   - Decision Trees

2. **Linear Models:** ✓ Good with scaling
   - Logistic Regression (with feature scaling)
   - Linear SVM (with scaling)

3. **Ensemble Methods:** ✓ Recommended
   - Voting Classifier
   - Stacking

4. **Neural Networks:** ✓ Suitable
   - Fully connected networks
   - Consider with feature normalization

### Preprocessing Checklist
- [ ] Handle feature scaling (StandardScaler or MinMaxScaler)
- [ ] Split data: 70-80% train, 20-30% test
- [ ] Use stratified split to maintain class distribution
- [ ] Optional: Create validation set for hyperparameter tuning
- [ ] Consider feature selection techniques (correlation, RFE)

### Cross-Validation Strategy
- **Type:** Stratified K-Fold (k=5 or k=10)
- **Reason:** Maintains class distribution in each fold
- **Benefit:** More reliable performance estimation

### Performance Metrics
- **Primary:** AUC-ROC (robust to class imbalance, not needed here but good practice)
- **Secondary:** Accuracy, Precision, Recall, F1-Score
- **Business Metric:** Consider medical costs (false positive vs false negative)
- **Threshold Optimization:** Adjust decision threshold based on business requirements

### Class Imbalance Handling
- **Status:** Not strictly needed (ratio = 0.85)
- **Optional:** Can still use balanced_class_weight in models if desired
- **Approach:** Focus on stratified sampling and cross-validation

---

## 11. 📈 Generated Reports & Visualizations

### Files Generated

**Visualizations:**
1. `target_distribution.png` - Bar chart and pie chart of target classes
2. `histograms_numerical_features.png` - Distribution histograms for all features
3. `correlation_heatmap.png` - Correlation matrix heatmap
4. `boxplots_outliers.png` - Box plots for outlier detection
5. `pairwise_relationships.png` - Scatter matrix of top 5 features
6. `feature_distributions_by_target.png` - Violin plots by target class

**Reports:**
1. `EDA_Summary_Report.txt` - Text summary of key findings
2. `EDA_Report.html` - Interactive HTML report with all visualizations
3. `README_EDA.md` - This comprehensive guide

---

## 12. ✨ Conclusion

The Heart Disease dataset is **highly suitable for machine learning model development** with:

✓ **Excellent Data Quality** - Complete, balanced, and clean
✓ **Clear Predictive Signals** - Multiple features show strong correlation
✓ **Good Feature Diversity** - Mix of continuous and categorical variables
✓ **Ready for Production** - Can proceed directly to model development

### Next Steps
1. Implement feature scaling/normalization
2. Perform train-test split (stratified)
3. Select appropriate baseline model
4. Train and evaluate model
5. Perform hyperparameter tuning
6. Final model evaluation and interpretation

### Expected Performance Baseline
- **Accuracy Target:** 75-85% (based on feature correlations and data quality)
- **AUC-ROC Target:** 0.80-0.90 (given moderate feature correlations)
- **Precision/Recall Trade-off:** Depends on business requirements

---

## 📞 Contact & References

**Dataset Source:** UCI Heart Disease Dataset
**Analysis Date:** July 10, 2026
**Tools Used:** Python, Pandas, Scikit-learn, Matplotlib, Seaborn

---

## 🔧 How to Run the Analysis

```bash
# Run EDA analysis
python src/eda_analysis.py

# Generate HTML report
python src/generate_html_report.py

# View the interactive report
open reports/EDA_Report.html  # macOS
# or
xdg-open reports/EDA_Report.html  # Linux
# or
start reports/EDA_Report.html  # Windows
```

---

**End of EDA Report**
