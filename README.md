# 📊 AI Job Market Analytics Dashboard

## Executive Summary

This is a comprehensive interactive Streamlit dashboard for analyzing the global AI job market. The application provides deep insights into salary equity gaps, skill demand patterns, market concentration risks, and predictive analytics across multiple geographic regions and industries.

**Live Dashboard**: [Running Locally via Streamlit]

---

## 🎯 Problem Statement

The AI talent market exhibits significant gaps across multiple dimensions:

### Key Gaps Analyzed:
- **💰 Salary Equity Gap**: 3.4x multiplier between entry-level and senior positions
- **🌍 Remote Work Adoption**: 25-84% variance in remote job availability
- **📊 Skill Demand-Supply Mismatch**: High-demand skills vs actual availability
- **🗺️ Geographic Disparity**: Regional concentration and compensation variance
- **📈 Market Concentration Risk**: Job and salary distribution risks

---

## 📁 Project Structure

```
DVA Dashboard/
├── app.py                          # Main Streamlit application
├── data_loader.py                  # Data loading and preprocessing
├── visualization_charts.py         # All chart generation functions
├── analytics_engine.py             # Core analytics and predictions
├── financial_models.py             # RAROC, stress testing, projections
├── outlier_detection.py            # Anomaly detection methods
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── PROBLEM_STATEMENT.md            # Detailed gap analysis
├── ai_jobs.csv                     # 50,000+ job records
├── country_ai_trends.csv           # Regional trend data
├── skills_demand.csv               # 224,600+ skill records
├── job_title_mapping.csv           # Job title standardization
└── data_dictionary.csv             # Field definitions
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip or conda package manager
- 4GB+ RAM recommended

### Installation

1. **Clone/Download Repository**
   ```bash
   cd "DVA Dashboard"
   ```

2. **Create Virtual Environment** (Recommended)
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure Data Files**
   - Place all CSV files in the same directory as `app.py`
   - Required files: `ai_jobs.csv`, `country_ai_trends.csv`, `skills_demand.csv`

5. **Run Dashboard**
   ```bash
   streamlit run app.py
   ```

6. **Access Dashboard**
   - Open browser to: `http://localhost:8501`
   - Default browser should open automatically

---

## 📊 Dashboard Features

### 1. 🏠 Executive Summary
- Key metrics: Total jobs, average salary, countries covered, HVC count
- Geographic distribution (Pareto chart)
- Experience level salary analysis
- Company type comparison
- Year-over-year trends

### 2. 📈 Gap Analysis
- **Salary Equity Gap**: Experience level vs geographic multipliers
- **Remote Work Gap**: Regional adoption rate variance
- **Industry Gap**: Sector-specific compensation analysis
- **Market Concentration**: HHI risk metrics

### 3. 💼 Salary Analysis
- Analysis by: Experience, Country, Industry, Company Type, Remote Status
- Pareto distribution charts
- Dual-axis volume vs compensation
- Comparative data tables

### 4. 🎯 High-Value Users (HVC)
- HVC identification (75th+ percentile score)
- Geographic and industry distribution
- Score composition: Experience, Industry, Salary, Flexibility, Company
- ROC curve for classification model

### 5. 📊 Pareto & Growth
- **Pareto Analysis**: 80/20 rule application (20% of factors = 80% of impact)
- **Growth Trends**: Job volume and salary trends over time
- **Cumulative Performance Tracker**: Tracking both period and cumulative metrics

### 6. 🔍 Outlier Detection
- **Z-Score Method**: Statistical outlier identification
- **IQR Method**: Interquartile range-based detection
- **Isolation Forest**: Anomaly detection algorithm
- **Modified Z-Score**: Robust method using MAD
- **Combined Methods**: Consensus outlier identification
- **Salary Anomalies**: Specific patterns (e.g., high salary, low experience)
- Interactive outlier visualization

### 7. 💰 Financial Models
- **RAROC Analysis**: Risk-Adjusted Return on Capital
  - Formula: (Net Income) / (Risk-Weighted Assets)
  - Calculated by country and role category
  - Waterfall breakdown showing component contributions
  
- **Model Trust Chart**: 
  - Accuracy: Predictive performance
  - Trust Score: Reliability indicator
  - MAE & MAD metrics
  
- **Capital Allocation**:
  - Optimal allocation across dimensions
  - ROI-based distribution
  - Risk-adjusted scoring
  
- **Performance Metrics**:
  - Mean, Median, Std Dev, Coefficient of Variation

### 8. 🎲 Stress Testing
- **Global Scenarios**: Severe Bear (-50%), Bear (-20%), Base, Bull (+15%), Extreme Bull (+50%)
- **Dimension-Specific**: Stress tests by country, industry, company type
- **Sensitivity Analysis**: Parameter impact ranges
- **Probability-weighted outcomes**

### 9. 🧮 Predictions & Trends
- **Salary Forecasting**: Linear regression-based predictions
- **Confidence Intervals**: ±10% bands for uncertainty
- **6-Quarter Rolling Projection**: Quarterly forecasts with trend analysis
- **Multiple Methods**: Linear, exponential, moving average approaches

### 10. ⚡ Advanced Analytics
- **What-If Analysis**: Scenario impact with heatmaps
- **Market Seasonality**: Temporal pattern analysis
- **Skill Demand**: Top skills and category distribution
- **Comparative Analysis**: Cross-dimensional comparison matrices

---

## 📈 Visualizations Included

### Chart Types
- ✅ **Pareto Charts**: 80/20 cumulative distribution with target line
- ✅ **Scatter Plots**: Multi-dimensional with color/size encoding
- ✅ **Historical Prediction**: With confidence intervals
- ✅ **Dual-Axis Charts**: Bar + line for volume/value relationships
- ✅ **Outlier Detection Plot**: Normal vs anomaly highlighting
- ✅ **Comparison Matrix Heatmaps**: Cross-dimensional analysis
- ✅ **Growth Trends**: Multi-line series tracking
- ✅ **Cumulative Performance**: Period + running total
- ✅ **Seasonality Heatmaps**: Temporal pattern visualization
- ✅ **ROC Curves**: Model performance evaluation
- ✅ **Performance Tables**: Key metrics display
- ✅ **Stress Test Scenarios**: Comparative scenario analysis
- ✅ **SHAP Heatmaps**: Feature importance visualization
- ✅ **Waterfall Charts**: RAROC component breakdown
- ✅ **Rolling Projections**: Time-series forecasts

---

## 🔧 Core Modules

### `data_loader.py`
```python
# Load and preprocess all datasets
loader = DataLoader(".")
data = loader.load_all_data()
jobs = loader.preprocess_ai_jobs()
skills = loader.preprocess_skills()
```

### `analytics_engine.py`
```python
# Core analytics functions
outliers = AnalyticsEngine.identify_outliers_zscore(data, 'salary_col')
hvc = AnalyticsEngine.hvc_identification(data)
gap_analysis = AnalyticsEngine.salary_gap_analysis(data)
predictions = AnalyticsEngine.predict_future_salary(data, years=3)
```

### `visualization_charts.py`
```python
# Generate all chart types
fig = ChartsGenerator.pareto_chart(data, 'category', 'value')
fig = ChartsGenerator.roc_curve(y_true, y_score)
fig = ChartsGenerator.comparison_matrix_heatmap(data)
```

### `financial_models.py`
```python
# Financial analysis
raroc = FinancialModels.calculate_raroc(data)
stress = FinancialModels.stress_test_scenarios(data)
projection = FinancialModels.rolling_projection(data, periods=6)
```

### `outlier_detection.py`
```python
# Multiple outlier detection methods
outliers = OutlierDetector.zscore_outliers(data, 'column')
outliers = OutlierDetector.isolation_forest_outliers(data, features)
combined = OutlierDetector.combined_outlier_detection(data, 'column')
```

---

## 📊 Data Dictionary

### ai_jobs.csv (50,002 records)
| Column | Type | Description |
|--------|------|-------------|
| job_id | string | Unique job identifier |
| job_title | string | Original position title |
| company_type | string | Startup / MNC / Research Lab |
| industry | string | Finance / Tech / Healthcare / Education / Retail |
| country | string | Job location country |
| city | string | Job location city |
| remote_type | string | Remote / Hybrid / Onsite |
| experience_level | string | Entry / Mid / Senior |
| min_experience_years | int | Years required |
| salary_min_usd | float | Minimum annual salary |
| salary_max_usd | float | Maximum annual salary |
| employment_type | string | Full-time / Part-time / Contract |
| posted_year | int | Year job was posted |
| company_size | string | Small / Medium / Large |

### country_ai_trends.csv (44 records)
| Column | Type | Description |
|--------|------|-------------|
| country | string | Country name |
| year | int | Year |
| total_ai_jobs | int | Jobs in that year |
| avg_salary_usd | float | Average salary |
| remote_percentage | float | % remote jobs |
| top_skill | string | Most demanded skill |

### skills_demand.csv (224,607 records)
| Column | Type | Description |
|--------|------|-------------|
| job_id | string | Job identifier |
| skill | string | Technical skill name |
| skill_category | string | Programming / ML / Cloud |
| skill_level | string | Basic / Intermediate / Advanced |

---

## 🎯 Key Metrics Explained

### RAROC (Risk-Adjusted Return on Capital)
```
RAROC = (Net Income) / (Risk-Weighted Assets) × 100

Interpretation:
- Higher RAROC = Better risk-adjusted returns
- Typical range: 0-100%+
- Used to compare opportunities across risk profiles
```

### HVC Score (High-Value User)
```
Components:
- Experience (25%): Senior preferred
- Industry (20%): Finance/Tech premium
- Salary (30%): Higher = more valuable
- Flexibility (15%): Remote valued
- Company (10%): MNC > Research Lab > Startup

Threshold: 75th percentile for HVC classification
```

### HHI (Herfindahl-Hirschman Index)
```
HHI = Σ(market_share%)²

Interpretation:
- < 0.15: Competitive market
- 0.15-0.25: Moderate concentration
- > 0.25: Highly concentrated (risky)
```

---

## 🔐 Advanced Features

### Stress Testing
Tests market resilience across scenarios:
- **Severe Bear** (-50%): Economic crisis
- **Bear Case** (-20%): Market downturn
- **Base Case** (0%): Current trajectory
- **Bull Case** (+15%): Market growth
- **Extreme Bull** (+50%): Boom scenario

### What-If Analysis
Heatmap-based scenario analysis showing:
- Category-specific improvements
- Percentage change vs baseline
- Distribution percentage
- Count of observations

### Outlier Detection
7 complementary methods:
1. Z-Score (statistical)
2. IQR (quartile-based)
3. Modified Z-Score (robust)
4. Isolation Forest (ML-based)
5. Local Outlier Factor (density-based)
6. Mahalanobis Distance (multivariate)
7. DBSCAN (clustering)

### Predictive Models
- Linear regression for trends
- Exponential growth modeling
- Moving average forecasting
- Confidence interval generation

---

## 📱 Usage Examples

### Example 1: Salary Gap Analysis
```python
from analytics_engine import AnalyticsEngine

gap = AnalyticsEngine.salary_gap_analysis(jobs)
# Returns: gaps by experience, country, industry, company type, remote
print(gap['gap_by_country'])
```

### Example 2: Identify High-Value Users
```python
hvc_data = AnalyticsEngine.hvc_identification(jobs)
hvcs = hvc_data[hvc_data['is_hvc']]
print(f"Found {len(hvcs)} HVCs")
```

### Example 3: Outlier Detection
```python
outliers = OutlierDetector.isolation_forest_outliers(
    jobs, ['avg_salary_usd', 'min_experience_years']
)
print(f"Detected {len(outliers)} anomalies")
```

### Example 4: RAROC Analysis
```python
raroc = FinancialModels.calculate_raroc(jobs)
waterfall = FinancialModels.generate_raroc_waterfall(raroc, 'country')
```

### Example 5: Salary Forecasting
```python
forecast = AnalyticsEngine.predict_future_salary(jobs, years_ahead=5)
print(forecast)  # DataFrame with predictions and confidence intervals
```

---

## 🐛 Troubleshooting

### Issue: Module not found error
**Solution**: Ensure all Python files are in same directory as `app.py`

### Issue: Data files not loading
**Solution**: Verify CSV files are in same directory and paths match exactly

### Issue: Slow performance
**Solution**: 
- Reduce data sample in `data_loader.py`
- Run on machine with 4GB+ RAM
- Close other applications

### Issue: Streamlit not updating
**Solution**: 
```bash
streamlit cache clear
streamlit run app.py
```

### Issue: Memory error
**Solution**: 
- Reduce contamination parameter in outlier detection
- Process data in chunks
- Increase available RAM

---

## 🚀 Deployment

### Deploy to Streamlit Cloud
```bash
# 1. Push to GitHub
git push origin main

# 2. Go to: streamlit.io/cloud
# 3. Connect GitHub repository
# 4. Select app.py as main file
# 5. Deploy!
```

### Deploy Locally (Production)
```bash
# Use gunicorn for stability
pip install gunicorn
gunicorn --workers 4 --threads 2 app.py
```

### Docker Deployment
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

---

## 📈 Future Enhancements

- [ ] Real-time data integration (API connections)
- [ ] Advanced ML models (Neural Networks)
- [ ] User authentication & multi-user support
- [ ] Custom report generation (PDF export)
- [ ] Database backend (PostgreSQL/MongoDB)
- [ ] Advanced NLP for skill extraction
- [ ] Recommendation engine
- [ ] A/B testing framework
- [ ] Real-time notifications/alerts
- [ ] Mobile-responsive UI

---

## 📜 License

This project is provided as-is for educational and analytical purposes.

---

## 👥 Support

For issues, questions, or suggestions:
1. Check the Troubleshooting section
2. Review data quality in CSV files
3. Verify Python and package versions
4. Check Streamlit documentation

---

## 📚 References

### Key Concepts
- **RAROC**: Introduced by Bankers Trust, now industry standard
- **HHI**: Used by DOJ/FTC for market concentration analysis
- **Outlier Detection**: Applied in fraud detection, quality control
- **What-If Analysis**: Common in scenario planning and risk management

### Technologies
- **Streamlit**: Fast web app framework for data science
- **Plotly**: Interactive visualization library
- **Scikit-learn**: Machine learning algorithms
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing

---

## 🎓 Learning Resources

- Streamlit Documentation: https://docs.streamlit.io
- Plotly Guide: https://plotly.com/python/
- Scikit-learn Tutorial: https://scikit-learn.org/stable/
- Data Science Handbook: https://jakevdp.github.io/PythonDataScienceHandbook/

---

## 📊 Dashboard Screenshots & Walkthrough

### Main Dashboard Flow:
1. **Executive Summary**: Get key KPIs at a glance
2. **Gap Analysis**: Deep dive into market gaps
3. **Salary Analysis**: Detailed compensation breakdown
4. **HVC Analysis**: Identify premium talent
5. **Pareto Analysis**: Apply 80/20 rule
6. **Outlier Detection**: Find anomalies
7. **Financial Models**: RAROC and capital allocation
8. **Stress Testing**: Test resilience
9. **Predictions**: Forecast trends
10. **Advanced Analytics**: What-if and seasonality

---

**Version**: 1.0.0  
**Last Updated**: January 20, 2026  
**Status**: Production Ready ✅

Made with ❤️ for Data-Driven Decision Making
