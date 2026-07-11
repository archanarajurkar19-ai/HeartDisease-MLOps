"""
Generate an interactive HTML EDA report
"""

# Create HTML report
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Heart Disease Dataset - EDA Report</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            line-height: 1.6;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }

        .header {
            background: white;
            border-radius: 10px;
            padding: 40px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            text-align: center;
        }

        .header h1 {
            color: #667eea;
            font-size: 2.5em;
            margin-bottom: 10px;
        }

        .header p {
            color: #666;
            font-size: 1.1em;
        }

        .section {
            background: white;
            border-radius: 10px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }

        .section h2 {
            color: #667eea;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
            margin-bottom: 20px;
            font-size: 1.8em;
        }

        .section h3 {
            color: #764ba2;
            margin-top: 20px;
            margin-bottom: 10px;
        }

        .content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 20px;
        }

        .content-full {
            display: grid;
            grid-template-columns: 1fr;
            gap: 20px;
        }

        .stat-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }

        .stat-box .number {
            font-size: 2.5em;
            font-weight: bold;
            margin-bottom: 10px;
        }

        .stat-box .label {
            font-size: 1em;
            opacity: 0.9;
        }

        .insights {
            background: #f8f9fa;
            border-left: 4px solid #667eea;
            padding: 20px;
            margin: 15px 0;
            border-radius: 5px;
        }

        .insights ul {
            list-style: none;
            padding-left: 0;
        }

        .insights li {
            padding: 8px 0;
            padding-left: 25px;
            position: relative;
        }

        .insights li:before {
            content: "✓";
            position: absolute;
            left: 0;
            color: #667eea;
            font-weight: bold;
        }

        .table-container {
            overflow-x: auto;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
        }

        table th {
            background: #667eea;
            color: white;
            padding: 12px;
            text-align: left;
            font-weight: 600;
        }

        table td {
            padding: 10px 12px;
            border-bottom: 1px solid #e0e0e0;
        }

        table tr:hover {
            background: #f5f5f5;
        }

        .image-container {
            text-align: center;
            margin: 20px 0;
        }

        .image-container img {
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }

        .image-label {
            color: #666;
            font-style: italic;
            margin-top: 10px;
        }

        .footer {
            background: white;
            border-radius: 10px;
            padding: 30px;
            text-align: center;
            margin-top: 30px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            color: #666;
        }

        .badge {
            display: inline-block;
            background: #2ecc71;
            color: white;
            padding: 5px 10px;
            border-radius: 20px;
            font-size: 0.9em;
            margin: 5px;
        }

        .warning-badge {
            background: #f39c12;
        }

        .danger-badge {
            background: #e74c3c;
        }

        @media (max-width: 768px) {
            .content {
                grid-template-columns: 1fr;
            }

            .header h1 {
                font-size: 1.8em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🏥 Heart Disease Dataset</h1>
            <p>Comprehensive Exploratory Data Analysis Report</p>
            <p style="font-size: 0.95em; color: #999; margin-top: 10px;">Generated on July 10, 2026</p>
        </div>

        <!-- Dataset Overview -->
        <div class="section">
            <h2>📊 Dataset Overview</h2>
            <div class="content">
                <div class="stat-box">
                    <div class="number">303</div>
                    <div class="label">Total Samples</div>
                </div>
                <div class="stat-box">
                    <div class="number">14</div>
                    <div class="label">Total Features</div>
                </div>
                <div class="stat-box">
                    <div class="number">13</div>
                    <div class="label">Numerical Features</div>
                </div>
                <div class="stat-box">
                    <div class="number">0</div>
                    <div class="label">Missing Values</div>
                </div>
            </div>

            <h3>Key Features</h3>
            <p>The dataset contains the following features:</p>
            <ul class="insights">
                <li><strong>age:</strong> Age of the patient (29-77 years)</li>
                <li><strong>sex:</strong> Gender (0=Female, 1=Male)</li>
                <li><strong>cp:</strong> Chest pain type (1-4)</li>
                <li><strong>trestbps:</strong> Resting blood pressure (94-200 mmHg)</li>
                <li><strong>chol:</strong> Serum cholesterol (126-564 mg/dl)</li>
                <li><strong>fbs:</strong> Fasting blood sugar (0 or 1)</li>
                <li><strong>restecg:</strong> Resting electrocardiographic results (0-2)</li>
                <li><strong>thalach:</strong> Maximum heart rate achieved (71-202 bpm)</li>
                <li><strong>exang:</strong> Exercise induced angina (0 or 1)</li>
                <li><strong>oldpeak:</strong> ST depression (0-6.2)</li>
                <li><strong>slope:</strong> Slope of ST segment (1-3)</li>
                <li><strong>ca:</strong> Number of major vessels (0-3)</li>
                <li><strong>thal:</strong> Thalassemia (3-7)</li>
                <li><strong>target:</strong> Presence of heart disease (0=No, 1=Yes)</li>
            </ul>
        </div>

        <!-- Missing Values Analysis -->
        <div class="section">
            <h2>✅ Missing Values Analysis</h2>
            <div class="insights">
                <ul>
                    <li>Total Missing Values: <strong>0</strong></li>
                    <li>Data Quality: <span class="badge">Excellent</span></li>
                    <li>No imputation required - dataset is complete</li>
                </ul>
            </div>
            <p>The dataset has excellent data quality with no missing values across any of the 14 features. This indicates that the data preprocessing was thorough and all records are complete.</p>
        </div>

        <!-- Target Class Distribution -->
        <div class="section">
            <h2>🎯 Target Class Distribution</h2>
            <div class="content">
                <div>
                    <h3>Class Distribution</h3>
                    <table>
                        <tr>
                            <th>Class</th>
                            <th>Count</th>
                            <th>Percentage</th>
                        </tr>
                        <tr>
                            <td>Class 0 (No Disease)</td>
                            <td>164</td>
                            <td>54.13%</td>
                        </tr>
                        <tr>
                            <td>Class 1 (Disease)</td>
                            <td>139</td>
                            <td>45.87%</td>
                        </tr>
                    </table>
                </div>
                <div class="image-container">
                    <img src="target_distribution.png" alt="Target Distribution">
                    <div class="image-label">Target Class Distribution Visualization</div>
                </div>
            </div>

            <h3>Analysis</h3>
            <div class="insights">
                <ul>
                    <li>The classes are <span class="badge">well-balanced</span> with no significant imbalance</li>
                    <li>Class ratio (Disease/Healthy): 0.85 - Nearly balanced distribution</li>
                    <li>No need for special handling of class imbalance</li>
                </ul>
            </div>
        </div>

        <!-- Histograms of Numerical Features -->
        <div class="section">
            <h2>📈 Histograms of Numerical Features</h2>
            <div class="image-container">
                <img src="histograms_numerical_features.png" alt="Histograms">
                <div class="image-label">Distribution of All Numerical Features</div>
            </div>

            <h3>Distribution Characteristics</h3>
            <div class="insights">
                <ul>
                    <li><strong>Age:</strong> Approximately normal distribution, centered around 54-56 years</li>
                    <li><strong>Sex:</strong> Binary feature (0/1) with most patients being male (68%)</li>
                    <li><strong>Cholesterol:</strong> Right-skewed with some extreme high values</li>
                    <li><strong>Heart Rate:</strong> Approximately normal distribution, centered around 150 bpm</li>
                    <li><strong>Blood Pressure:</strong> Approximately normal distribution</li>
                    <li><strong>Other features:</strong> Show categorical or ordinal patterns</li>
                </ul>
            </div>
        </div>

        <!-- Correlation Analysis -->
        <div class="section">
            <h2>🔗 Correlation Analysis</h2>
            <div class="image-container">
                <img src="correlation_heatmap.png" alt="Correlation Heatmap">
                <div class="image-label">Correlation Matrix Heatmap</div>
            </div>

            <h3>Top Features Correlated with Target</h3>
            <table>
                <tr>
                    <th>Rank</th>
                    <th>Feature</th>
                    <th>Correlation</th>
                    <th>Strength</th>
                </tr>
                <tr>
                    <td>1</td>
                    <td><strong>thal</strong> (Thalassemia)</td>
                    <td><strong>0.522</strong></td>
                    <td><span class="badge">Strong</span></td>
                </tr>
                <tr>
                    <td>2</td>
                    <td><strong>ca</strong> (Vessels)</td>
                    <td><strong>0.460</strong></td>
                    <td><span class="badge">Moderate</span></td>
                </tr>
                <tr>
                    <td>3</td>
                    <td><strong>exang</strong> (Exercise Angina)</td>
                    <td><strong>0.432</strong></td>
                    <td><span class="badge">Moderate</span></td>
                </tr>
                <tr>
                    <td>4</td>
                    <td><strong>oldpeak</strong> (ST Depression)</td>
                    <td><strong>0.425</strong></td>
                    <td><span class="badge">Moderate</span></td>
                </tr>
                <tr>
                    <td>5</td>
                    <td><strong>cp</strong> (Chest Pain)</td>
                    <td><strong>0.414</strong></td>
                    <td><span class="badge">Moderate</span></td>
                </tr>
                <tr>
                    <td>-</td>
                    <td><strong>thalach</strong> (Max Heart Rate)</td>
                    <td><strong>-0.417</strong></td>
                    <td><span class="badge warning-badge">Negative</span></td>
                </tr>
            </table>

            <h3>Key Insights</h3>
            <div class="insights">
                <ul>
                    <li><strong>thal</strong> is the strongest predictor of heart disease presence</li>
                    <li><strong>Number of vessels</strong> shows strong association with disease</li>
                    <li><strong>Exercise-induced angina</strong> is an important indicator</li>
                    <li><strong>Maximum heart rate</strong> shows negative correlation (higher HR = lower disease risk)</li>
                    <li>Most correlations are moderate, suggesting multiple features contribute to prediction</li>
                </ul>
            </div>
        </div>

        <!-- Box Plots for Outlier Detection -->
        <div class="section">
            <h2>🔍 Outlier Detection Analysis</h2>
            <div class="image-container">
                <img src="boxplots_outliers.png" alt="Box Plots">
                <div class="image-label">Box Plots for Outlier Detection (IQR Method)</div>
            </div>

            <h3>Outlier Summary</h3>
            <table>
                <tr>
                    <th>Feature</th>
                    <th>Outlier Count</th>
                    <th>Percentage</th>
                    <th>Assessment</th>
                </tr>
                <tr>
                    <td>fbs (Fasting Blood Sugar)</td>
                    <td>45</td>
                    <td>14.85%</td>
                    <td><span class="badge warning-badge">Moderate</span></td>
                </tr>
                <tr>
                    <td>cp (Chest Pain Type)</td>
                    <td>23</td>
                    <td>7.59%</td>
                    <td><span class="badge">Minor</span></td>
                </tr>
                <tr>
                    <td>ca (Vessels)</td>
                    <td>20</td>
                    <td>6.60%</td>
                    <td><span class="badge">Minor</span></td>
                </tr>
                <tr>
                    <td>trestbps (Blood Pressure)</td>
                    <td>9</td>
                    <td>2.97%</td>
                    <td><span class="badge">Minimal</span></td>
                </tr>
                <tr>
                    <td>chol (Cholesterol)</td>
                    <td>5</td>
                    <td>1.65%</td>
                    <td><span class="badge">Minimal</span></td>
                </tr>
                <tr>
                    <td>oldpeak (ST Depression)</td>
                    <td>5</td>
                    <td>1.65%</td>
                    <td><span class="badge">Minimal</span></td>
                </tr>
                <tr>
                    <td>thalach (Max Heart Rate)</td>
                    <td>1</td>
                    <td>0.33%</td>
                    <td><span class="badge">Minimal</span></td>
                </tr>
            </table>

            <h3>Key Findings</h3>
            <div class="insights">
                <ul>
                    <li><strong>Total Outliers Detected:</strong> 108 across all features</li>
                    <li><strong>Method Used:</strong> Interquartile Range (IQR) - 1.5 × IQR threshold</li>
                    <li>Most outliers are legitimate medical values, not errors</li>
                    <li>Categorical features (fbs, cp, ca) naturally have more "outliers" due to discrete values</li>
                    <li>Consider retaining outliers as they may represent real medical conditions</li>
                </ul>
            </div>
        </div>

        <!-- Pairwise Relationships -->
        <div class="section">
            <h2>🔀 Pairwise Relationships (Top 5 Features)</h2>
            <div class="image-container">
                <img src="pairwise_relationships.png" alt="Pairwise Relationships">
                <div class="image-label">Scatter Matrix of Top 5 Correlated Features with Target</div>
            </div>

            <h3>Analyzed Features</h3>
            <p>This visualization shows pairwise relationships between the top 5 features most correlated with the target variable:</p>
            <div class="insights">
                <ul>
                    <li><strong>thal</strong> - Thalassemia type</li>
                    <li><strong>ca</strong> - Number of major vessels</li>
                    <li><strong>exang</strong> - Exercise induced angina</li>
                    <li><strong>oldpeak</strong> - ST depression induced by exercise</li>
                    <li><strong>cp</strong> - Chest pain type</li>
                </ul>
            </div>

            <h3>Pattern Observations</h3>
            <div class="insights">
                <ul>
                    <li>Clear separation between healthy (green) and diseased (red) patients for most features</li>
                    <li>Categorical features show distinct clusters</li>
                    <li>Continuous features show overlapping but distinguishable distributions</li>
                    <li>Multiple features needed for accurate prediction (no single perfect separator)</li>
                </ul>
            </div>
        </div>

        <!-- Feature Distributions by Target -->
        <div class="section">
            <h2>📊 Feature Distributions by Target Class</h2>
            <div class="image-container">
                <img src="feature_distributions_by_target.png" alt="Feature Distributions by Target">
                <div class="image-label">Violin Plots - Feature Distributions for Healthy vs Disease Cases</div>
            </div>

            <h3>Interpretation</h3>
            <p>Violin plots show the full distribution of each feature separated by target class:</p>
            <div class="insights">
                <ul>
                    <li>Wide sections indicate many data points at that value</li>
                    <li>Vertical lines show range (min to max)</li>
                    <li>White dots show median values</li>
                    <li>Differences in distributions suggest predictive power</li>
                </ul>
            </div>
        </div>

        <!-- Key Insights & Recommendations -->
        <div class="section">
            <h2>💡 Key Insights & Recommendations</h2>

            <h3>Data Quality Assessment</h3>
            <div class="insights">
                <ul>
                    <li><span class="badge">✓ Complete Data</span> - No missing values across any feature</li>
                    <li><span class="badge">✓ Well-Balanced</span> - Target classes are evenly distributed (54% vs 46%)</li>
                    <li><span class="badge">✓ Suitable Format</span> - All numerical data, ready for ML models</li>
                    <li><span class="badge warning-badge">⚠ Outliers Present</span> - 108 outliers detected but mostly valid medical values</li>
                </ul>
            </div>

            <h3>Feature Engineering Recommendations</h3>
            <div class="insights">
                <ul>
                    <li>Apply <strong>standardization/normalization</strong> for distance-based models (KNN, SVM)</li>
                    <li><strong>Feature scaling</strong> beneficial for neural networks and linear models</li>
                    <li>Consider <strong>polynomial features</strong> for non-linear relationships</li>
                    <li>Top 5 features sufficient for baseline model (may reduce to focus on strong predictors)</li>
                </ul>
            </div>

            <h3>Model Development Suggestions</h3>
            <div class="insights">
                <ul>
                    <li><strong>Tree-based Models:</strong> Random Forest, XGBoost (handle scale differences well)</li>
                    <li><strong>Linear Models:</strong> Logistic Regression (with scaling)</li>
                    <li><strong>Ensemble Methods:</strong> Gradient Boosting, Voting Classifier</li>
                    <li><strong>Neural Networks:</strong> Suitable given feature size and distribution</li>
                    <li><strong>Cross-validation:</strong> Stratified K-Fold for balanced classes</li>
                </ul>
            </div>

            <h3>Performance Metrics to Track</h3>
            <div class="insights">
                <ul>
                    <li><strong>Primary Metric:</strong> AUC-ROC (handles imbalance well)</li>
                    <li><strong>Secondary Metrics:</strong> Precision, Recall, F1-Score</li>
                    <li><strong>Threshold Optimization:</strong> Consider medical cost of false positives vs false negatives</li>
                    <li><strong>Cross-validation Score:</strong> Monitor for overfitting/underfitting</li>
                </ul>
            </div>

            <h3>Data Preparation Checklist</h3>
            <div class="insights">
                <ul>
                    <li>✓ Data completeness verified</li>
                    <li>✓ Class distribution assessed</li>
                    <li>✓ Feature correlations analyzed</li>
                    <li>✓ Outliers detected and evaluated</li>
                    <li>→ Next: Feature scaling and train-test split</li>
                    <li>→ Next: Model selection and training</li>
                    <li>→ Next: Hyperparameter tuning</li>
                    <li>→ Next: Model evaluation and interpretation</li>
                </ul>
            </div>
        </div>

        <!-- Summary Statistics -->
        <div class="section">
            <h2>📋 Summary Statistics</h2>
            <h3>Numerical Features Overview</h3>
            <div class="table-container">
                <table>
                    <tr>
                        <th>Feature</th>
                        <th>Mean</th>
                        <th>Median</th>
                        <th>Std Dev</th>
                        <th>Min</th>
                        <th>Max</th>
                    </tr>
                    <tr>
                        <td>age</td>
                        <td>54.44</td>
                        <td>56.00</td>
                        <td>9.04</td>
                        <td>29.00</td>
                        <td>77.00</td>
                    </tr>
                    <tr>
                        <td>sex</td>
                        <td>0.68</td>
                        <td>1.00</td>
                        <td>0.47</td>
                        <td>0.00</td>
                        <td>1.00</td>
                    </tr>
                    <tr>
                        <td>cp</td>
                        <td>3.16</td>
                        <td>3.00</td>
                        <td>0.96</td>
                        <td>1.00</td>
                        <td>4.00</td>
                    </tr>
                    <tr>
                        <td>trestbps</td>
                        <td>131.69</td>
                        <td>130.00</td>
                        <td>17.60</td>
                        <td>94.00</td>
                        <td>200.00</td>
                    </tr>
                    <tr>
                        <td>chol</td>
                        <td>246.69</td>
                        <td>241.00</td>
                        <td>51.78</td>
                        <td>126.00</td>
                        <td>564.00</td>
                    </tr>
                    <tr>
                        <td>thalach</td>
                        <td>149.61</td>
                        <td>153.00</td>
                        <td>22.88</td>
                        <td>71.00</td>
                        <td>202.00</td>
                    </tr>
                    <tr>
                        <td>oldpeak</td>
                        <td>1.04</td>
                        <td>0.80</td>
                        <td>1.16</td>
                        <td>0.00</td>
                        <td>6.20</td>
                    </tr>
                </table>
            </div>
        </div>

        <!-- Conclusion -->
        <div class="section">
            <h2>✨ Conclusion</h2>
            <p>The Heart Disease dataset is well-prepared for machine learning model development. It demonstrates:</p>
            <div class="insights">
                <ul>
                    <li><strong>Excellent Data Quality:</strong> Complete, balanced, and free of missing values</li>
                    <li><strong>Clear Predictive Signals:</strong> Multiple features show strong correlation with target variable</li>
                    <li><strong>Good Feature Diversity:</strong> Mix of continuous and categorical features</li>
                    <li><strong>Ready for Production:</strong> Can proceed directly to model development phase</li>
                </ul>
            </div>

            <p style="margin-top: 20px; font-weight: bold;">This dataset is suitable for building robust predictive models for heart disease detection. The next phase should focus on feature engineering, model selection, and hyperparameter optimization.</p>
        </div>

        <!-- Footer -->
        <div class="footer">
            <p>Exploratory Data Analysis Report</p>
            <p>Heart Disease Dataset | Generated on July 10, 2026</p>
            <p style="font-size: 0.9em; color: #999; margin-top: 15px;">All visualizations and analyses prepared using Python with Pandas, Matplotlib, Seaborn, and Plotly</p>
        </div>
    </div>
</body>
</html>
"""

# Save the HTML report
with open("reports/EDA_Report.html", "w") as f:
    f.write(html_content)

print("✓ Interactive HTML report generated successfully!")
print("✓ Report saved to: reports/EDA_Report.html")
