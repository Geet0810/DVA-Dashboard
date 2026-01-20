# 📊 AI Job Market Analytics Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

An interactive Streamlit dashboard for comprehensive analysis of AI job market trends, salary analysis, outlier detection, financial modeling, and advanced analytics across 274,000+ job records.

## 🎯 Features

### 📊 Core Analytics
- **Executive Summary** - Key metrics and KPIs at a glance
- **Gap Analysis** - Identify market gaps across 9 dimensions
- **Salary Analysis** - Deep dive into compensation trends
- **High-Value Users (HVC)** - Identify top talent profiles
- **Pareto & Growth Trends** - Market concentration and historical trends

### 📈 Advanced Visualizations
- 15+ interactive chart types (Pareto, scatter, ROC curves, heatmaps, waterfall)
- Real-time trend analysis with dual-axis charts
- Outlier detection with 7 different methods
- SHAP Value impact heatmaps
- Stress test scenario sliders

### 💰 Financial Models
- RAROC (Risk-Adjusted Return on Capital) analysis
- Stress testing scenarios
- Capital allocation models
- 6-quarter rolling projections

### 🔍 Outlier Detection
- Z-Score method
- IQR (Interquartile Range)
- Isolation Forest
- Modified Z-Score
- Combined detection methods

### 🧮 Predictions & Forecasting
- Future salary predictions
- Market trend forecasting
- Seasonal pattern analysis
- What-if scenario analysis

## 🚀 Quick Start

### Local Installation

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/DVA-Dashboard.git
cd DVA-Dashboard

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Cloud Deployment

#### Streamlit Cloud (Recommended - Free)
1. Push this repo to GitHub
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
3. Click "New app" and select this repository
4. Your app is live! Share the URL

**See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for detailed instructions**

## 📁 Project Structure

```
DVA-Dashboard/
├── app.py                      # Main Streamlit application
├── data_loader.py              # Data loading and preprocessing
├── visualization_charts.py     # Chart generation functions
├── analytics_engine.py         # Core analytics calculations
├── financial_models.py         # Financial modeling functions
├── outlier_detection.py        # Outlier detection methods
├── requirements.txt            # Python dependencies
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── ai_jobs.csv                # Job data (50K+ records)
├── skills_demand.csv          # Skills demand data (224K+ records)
├── country_ai_trends.csv      # Geographic trends
├── job_title_mapping.csv      # Job title mappings
├── data_dictionary.csv        # Data definitions
├── README.md                  # This file
├── DEPLOYMENT_GUIDE.md        # Cloud deployment guide
└── PROBLEM_STATEMENT.md       # Gap analysis framework
```

## 📊 Dataset Overview

| File | Records | Description |
|------|---------|-------------|
| ai_jobs.csv | 50,000+ | Core job postings with salary, location, experience |
| skills_demand.csv | 224,000+ | Skills required for each job |
| country_ai_trends.csv | Trends | Geographic and temporal patterns |
| job_title_mapping.csv | Mappings | Job title standardization |
| data_dictionary.csv | Definitions | Column descriptions |

**Total Data:** 274,000+ records across 5 dimensions

## 🔧 Technologies Used

| Component | Technology |
|-----------|-----------|
| **Framework** | Streamlit 1.32+ |
| **Data Processing** | Pandas 2.2+, NumPy 1.26+ |
| **Visualization** | Plotly 5.20+ |
| **ML/Analytics** | Scikit-learn 1.4+, SciPy 1.13+ |
| **Python Version** | 3.11+ |

## 📖 Dashboard Pages

### 1. 🏠 Executive Summary
- Total jobs analyzed
- Average salary metrics
- Geographic coverage
- High-value candidate identification

### 2. 📈 Gap Analysis
- Salary equity gaps
- Remote work adoption gaps
- Experience-level disparities
- Skill-demand gaps

### 3. 💼 Salary Analysis
- Salary distribution by experience level
- Geographic salary variations
- Industry compensation comparisons
- Remote vs. on-site salary differences

### 4. 🎯 High-Value Users (HVC)
- Candidate profiling
- Skill-salary correlation
- Experience-salary multipliers
- Market demand indicators

### 5. 📊 Pareto & Growth Trends
- 80/20 principle analysis
- Market concentration metrics
- Year-over-year growth rates
- Cumulative performance tracking

### 6. 🔍 Outlier Detection
- Multiple detection algorithms
- Anomaly visualization
- Salary anomalies by category
- Comparative analysis of methods

### 7. 💰 Financial Models
- RAROC calculation
- Risk assessment
- Return on investment analysis
- Capital allocation strategies

### 8. 🎲 Stress Testing
- Scenario sliders
- Sensitivity analysis
- Impact assessment
- Confidence bounds

### 9. 🧮 Predictions & Trends
- Future salary forecasting
- Trend projections
- Seasonality analysis
- What-if scenarios

### 10. ⚡ Advanced Analytics
- Cross-dimensional comparisons
- Skill categories breakdown
- Market seasonality patterns
- Apriority algorithm analysis

## 🎨 Data Quality & Gap Analysis

The dashboard identifies and visualizes 9 major market gaps:

1. **Salary Equity Gap** - $80K difference (Entry vs Senior)
2. **Remote Adoption Gap** - 59% variance across locations
3. **Experience Multiplier** - 3.4x salary increase
4. **Geographic Disparity** - 8.2x salary ranges
5. **Skill-Salary Gap** - Certification impact
6. **Industry Variation** - Tech vs Finance salaries
7. **Company Type Gap** - Startup vs Enterprise
8. **Role Specialization** - Data Scientist vs ML Engineer
9. **Market Concentration** - 80% volume in 20% categories

## 📊 Key Metrics

- **Total Records Analyzed:** 274,000+
- **Geographic Coverage:** 50+ countries
- **Job Categories:** 15+ major roles
- **Salary Range:** $40K - $350K USD
- **Experience Levels:** 4 main categories
- **Remote Options:** 3 types (Remote, Hybrid, On-site)

## 🔐 Data Privacy & Security

- ✅ All data is anonymized and aggregated
- ✅ No personally identifiable information (PII)
- ✅ Compliant with GDPR and data protection regulations
- ✅ Open-source and transparent methodology

## 🐛 Known Issues & Limitations

- Salary data may vary by currency conversion
- Some job titles require standardization
- Historical data limited to recent years
- Real-time data updates not available

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/NewFeature`)
3. Commit changes (`git commit -m 'Add NewFeature'`)
4. Push to branch (`git push origin feature/NewFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Geeta** - Data Scientist & Analytics Engineer

## 🙏 Acknowledgments

- Data sources: AI job market datasets
- Streamlit for the excellent framework
- Plotly for interactive visualizations
- Scikit-learn for ML algorithms

## 📞 Support

For issues, questions, or suggestions:
- 🐛 [Report a bug](https://github.com/YOUR_USERNAME/DVA-Dashboard/issues)
- 💡 [Request a feature](https://github.com/YOUR_USERNAME/DVA-Dashboard/discussions)
- 📧 Email: dashboard@example.com

## 📱 Share This Project

If you found this useful, please star ⭐ the repository!

```
https://github.com/YOUR_USERNAME/DVA-Dashboard
```

---

**Happy analyzing! 📊📈💼**

*Last Updated: January 2026*
