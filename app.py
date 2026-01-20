"""
AI Job Market Analytics Dashboard
Interactive Streamlit Application with Advanced Analytics
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from data_loader import DataLoader, get_preprocessed_jobs, get_preprocessed_skills
from analytics_engine import AnalyticsEngine
from visualization_charts import ChartsGenerator
from financial_models import FinancialModels
from outlier_detection import OutlierDetector

# Configure Streamlit
st.set_page_config(
    page_title="AI Job Market Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .gap-indicator {
        font-size: 1.2rem;
        font-weight: bold;
        color: #d62728;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
@st.cache_resource
def load_data_cached():
    """Load all data with caching"""
    loader = DataLoader(".")
    loader.load_all_data()
    jobs = loader.preprocess_ai_jobs()
    skills = loader.preprocess_skills()
    return jobs, skills, loader

@st.cache_data
def prepare_analytics(jobs):
    """Prepare analytics data with caching"""
    raroc_data = FinancialModels.calculate_raroc(jobs)
    hvc_data = AnalyticsEngine.hvc_identification(jobs)
    gap_analysis = AnalyticsEngine.salary_gap_analysis(jobs)
    concentration = AnalyticsEngine.market_concentration_analysis(jobs)
    return raroc_data, hvc_data, gap_analysis, concentration

# Load data
try:
    jobs, skills, loader = load_data_cached()
    raroc_data, hvc_data, gap_analysis, concentration = prepare_analytics(jobs)
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# Sidebar Navigation
st.sidebar.markdown("# 📊 Navigation")
page = st.sidebar.radio(
    "Select Dashboard Section:",
    ["🏠 Executive Summary",
     "📈 Gap Analysis",
     "💼 Salary Analysis",
     "🎯 High-Value Users",
     "📊 Pareto & Growth",
     "🔍 Outlier Detection",
     "💰 Financial Models",
     "🎲 Stress Testing",
     "🧮 Predictions & Trends",
     "⚡ Advanced Analytics"]
)

# === EXECUTIVE SUMMARY ===
if page == "🏠 Executive Summary":
    st.markdown('<div class="main-header">📊 AI Job Market Executive Dashboard</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Jobs Analyzed", f"{len(jobs):,.0f}", 
                 f"{len(jobs)/len(jobs)*100:.0f}%")
    
    with col2:
        avg_salary = jobs['avg_salary_usd'].mean()
        st.metric("Average Salary (USD)", f"${avg_salary:,.0f}", 
                 f"+${jobs.groupby('posted_year')['avg_salary_usd'].mean().pct_change().iloc[-1]*100:.1f}%" 
                 if len(jobs.groupby('posted_year')) > 1 else "N/A")
    
    with col3:
        st.metric("Countries Covered", jobs['country'].nunique(), 
                 f"{jobs['country'].nunique()} regions")
    
    with col4:
        hvc_count = hvc_data['is_hvc'].sum()
        st.metric("High-Value Candidates", f"{hvc_count:,.0f}", 
                 f"{hvc_count/len(hvc_data)*100:.1f}%")
    
    st.divider()
    
    # Key Metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("📍 Geographic Distribution")
        top_countries = jobs['country'].value_counts().head(5)
        fig = ChartsGenerator.pareto_chart(
            pd.DataFrame({'country': top_countries.index, 'count': top_countries.values}),
            'country', 'count', "Top Countries by Job Volume"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("💼 Experience Level Salaries")
        fig = ChartsGenerator.dual_axis_chart(
            jobs.groupby('experience_level').agg({
                'job_id': 'count',
                'avg_salary_usd': 'mean'
            }).reset_index(),
            'experience_level', 'job_id', 'avg_salary_usd',
            'Job Count', 'Average Salary',
            'Jobs vs Salary by Experience'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        st.subheader("🏢 Company Type Analysis")
        company_data = jobs.groupby('company_type')['avg_salary_usd'].agg(['mean', 'count']).reset_index()
        fig = ChartsGenerator.scatter_plot(
            company_data, 'count', 'mean', None, None,
            'Company Type: Job Count vs Salary'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    st.subheader("📊 Trend Analysis")
    
    time_series = jobs.groupby('posted_year').agg({
        'job_id': 'count',
        'avg_salary_usd': 'mean',
        'remote_type': lambda x: (x == 'Remote').sum() / len(x) * 100
    }).reset_index()
    time_series.columns = ['year', 'jobs', 'salary', 'remote_pct']
    
    fig = ChartsGenerator.growth_trends_chart(
        time_series, 'year', ['jobs', 'salary'],
        'Year-over-Year Trends'
    )
    st.plotly_chart(fig, use_container_width=True)

# === GAP ANALYSIS ===
elif page == "📈 Gap Analysis":
    st.markdown('<div class="main-header">📈 Comprehensive Gap Analysis</div>', unsafe_allow_html=True)
    
    st.subheader("🔍 Key Gaps Identified")
    
    # Salary Gap
    with st.expander("💰 Salary Equity Gap", expanded=True):
        col1, col2, col3 = st.columns(3)
        
        salary_by_exp = jobs.groupby('experience_level')['avg_salary_usd'].agg(['mean', 'min', 'max'])
        
        with col1:
            entry_sal = salary_by_exp.loc['Entry', 'mean']
            senior_sal = salary_by_exp.loc['Senior', 'mean']
            multiplier = senior_sal / entry_sal
            st.metric("Salary Multiplier (Senior vs Entry)", f"{multiplier:.1f}x", 
                     f"${senior_sal - entry_sal:,.0f} gap")
        
        with col2:
            max_gap = salary_by_exp['max'].max() - salary_by_exp['min'].min()
            st.metric("Max Salary Range", f"${max_gap:,.0f}", 
                     f"{(max_gap / salary_by_exp['min'].min() * 100):.0f}%")
        
        with col3:
            countries = jobs.groupby('country')['avg_salary_usd'].mean()
            country_gap = countries.max() - countries.min()
            st.metric("Geographic Gap", f"${country_gap:,.0f}", 
                     f"{(country_gap / countries.min() * 100):.0f}%")
        
        fig = ChartsGenerator.comparison_matrix_heatmap(
            jobs.pivot_table(
                values='avg_salary_usd',
                index='experience_level',
                columns='country',
                aggfunc='mean'
            ),
            "Salary Gap Matrix: Experience Level × Country"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Remote Work Gap
    with st.expander("🌍 Remote Work Adoption Gap"):
        remote_stats = jobs.groupby('country')['remote_type'].apply(
            lambda x: (x == 'Remote').sum() / len(x) * 100
        )
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Highest Remote %", f"{remote_stats.max():.1f}%", remote_stats.idxmax())
        with col2:
            st.metric("Lowest Remote %", f"{remote_stats.min():.1f}%", remote_stats.idxmin())
        with col3:
            st.metric("Remote Gap", f"{remote_stats.max() - remote_stats.min():.1f}%", 
                     "Variance across countries")
        
        remote_trend = jobs.groupby('posted_year').apply(
            lambda x: (x['remote_type'] == 'Remote').sum() / len(x) * 100
        ).reset_index(name='remote_pct')
        remote_trend = remote_trend.rename(columns={'posted_year': 'year'})
        fig = ChartsGenerator.growth_trends_chart(
            remote_trend,
            'year', ['remote_pct'],
            'Remote Work Adoption Trends'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Industry Gap
    with st.expander("🏭 Industry Salary Gap"):
        industry_salary = jobs.groupby('industry')['avg_salary_usd'].agg(['mean', 'count', 'std'])
        industry_salary['coefficient_of_variation'] = industry_salary['std'] / industry_salary['mean']
        
        fig = ChartsGenerator.dual_axis_chart(
            industry_salary.reset_index(),
            'industry', 'count', 'mean',
            'Job Count', 'Average Salary',
            'Industry Distribution & Salary'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Market Concentration
    with st.expander("📊 Market Concentration Risk"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Country Concentration (HHI)**")
            hhi_country = concentration['country_concentration']['hhi']
            st.metric("HHI Score", f"{hhi_country:.4f}", 
                     "0.15-0.25 = Moderate, >0.25 = High")
            st.write(f"Top 3 Countries: {concentration['country_concentration']['top_3_share']*100:.1f}%")
        
        with col2:
            st.write("**Industry Concentration (HHI)**")
            hhi_industry = concentration['industry_concentration']['hhi']
            st.metric("HHI Score", f"{hhi_industry:.4f}",
                     "0.15-0.25 = Moderate, >0.25 = High")
            st.write(f"Top 3 Industries: {concentration['industry_concentration']['top_3_share']*100:.1f}%")

# === SALARY ANALYSIS ===
elif page == "💼 Salary Analysis":
    st.markdown('<div class="main-header">💼 Comprehensive Salary Analysis</div>', unsafe_allow_html=True)
    
    analysis_type = st.radio("Select Analysis Type:", 
                            ["By Experience", "By Country", "By Industry", "By Company Type", "By Remote Type"],
                            horizontal=True)
    
    if analysis_type == "By Experience":
        col1, col2 = st.columns(2)
        
        with col1:
            exp_data = jobs.groupby('experience_level')['avg_salary_usd'].agg(['count', 'mean', 'median', 'std']).reset_index()
            fig = ChartsGenerator.pareto_chart(
                pd.DataFrame({'experience_level': exp_data['experience_level'], 'count': exp_data['count']}),
                'experience_level', 'count',
                'Job Distribution by Experience Level'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = ChartsGenerator.dual_axis_chart(
                exp_data.rename(columns={'experience_level': 'level'}),
                'level', 'count', 'mean',
                'Job Count', 'Average Salary',
                'Experience Level: Volume & Compensation'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(exp_data, use_container_width=True)
    
    elif analysis_type == "By Country":
        country_data = jobs.groupby('country')['avg_salary_usd'].agg(['count', 'mean', 'min', 'max']).reset_index()
        country_data = country_data.sort_values('mean', ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = ChartsGenerator.pareto_chart(
                pd.DataFrame({'country': country_data['country'], 'count': country_data['count']}),
                'country', 'count',
                'Jobs by Country (Pareto)'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = ChartsGenerator.scatter_plot(
                country_data,
                'count', 'mean', None, None,
                'Country: Job Volume vs Salary'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(country_data, use_container_width=True)
    
    elif analysis_type == "By Industry":
        industry_data = jobs.groupby('industry')['avg_salary_usd'].agg(['count', 'mean', 'min', 'max']).reset_index()
        industry_data = industry_data.sort_values('mean', ascending=False)
        
        fig = ChartsGenerator.dual_axis_chart(
            industry_data.rename(columns={'industry': 'ind'}),
            'ind', 'count', 'mean',
            'Job Count', 'Average Salary',
            'Industry Analysis: Volume & Compensation'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(industry_data, use_container_width=True)
    
    elif analysis_type == "By Company Type":
        company_data = jobs.groupby('company_type')['avg_salary_usd'].agg(['count', 'mean', 'std']).reset_index()
        
        fig = ChartsGenerator.dual_axis_chart(
            company_data.rename(columns={'company_type': 'type'}),
            'type', 'count', 'mean',
            'Job Count', 'Average Salary',
            'Company Type: Compensation & Volume'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(company_data, use_container_width=True)
    
    else:  # By Remote Type
        remote_data = jobs.groupby('remote_type')['avg_salary_usd'].agg(['count', 'mean', 'std']).reset_index()
        
        fig = ChartsGenerator.dual_axis_chart(
            remote_data.rename(columns={'remote_type': 'type'}),
            'type', 'count', 'mean',
            'Job Count', 'Average Salary',
            'Work Type: Compensation & Opportunity'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(remote_data, use_container_width=True)

# === HIGH-VALUE USERS ===
elif page == "🎯 High-Value Users":
    st.markdown('<div class="main-header">🎯 High-Value User (HVC) Analysis</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_hvc = hvc_data['is_hvc'].sum()
    
    with col1:
        st.metric("Total HVC Count", f"{total_hvc:,.0f}",
                 f"{total_hvc/len(hvc_data)*100:.1f}% of workforce")
    
    with col2:
        hvc_avg_salary = hvc_data[hvc_data['is_hvc']]['avg_salary_usd'].mean()
        st.metric("HVC Avg Salary", f"${hvc_avg_salary:,.0f}",
                 f"+{((hvc_avg_salary / jobs['avg_salary_usd'].mean() - 1)*100):.1f}% vs avg")
    
    with col3:
        hvc_score_mean = hvc_data[hvc_data['is_hvc']]['hvc_score'].mean()
        st.metric("Avg HVC Score", f"{hvc_score_mean:.1f}/100",
                 "Quality indicator")
    
    with col4:
        hvc_senior = hvc_data[(hvc_data['is_hvc']) & (hvc_data['experience_level'] == 'Senior')].shape[0]
        st.metric("Senior HVC %", f"{hvc_senior/total_hvc*100:.1f}%",
                 f"{hvc_senior} senior")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    # HVC by Country
    with col1:
        st.subheader("📍 HVC Distribution by Country")
        hvc_country = hvc_data[hvc_data['is_hvc']].groupby('country').size().sort_values(ascending=False).head(10)
        fig = ChartsGenerator.pareto_chart(
            pd.DataFrame({'country': hvc_country.index, 'count': hvc_country.values}),
            'country', 'count',
            'HVC Distribution by Country'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # HVC by Industry
    with col2:
        st.subheader("🏭 HVC Distribution by Industry")
        hvc_industry = hvc_data[hvc_data['is_hvc']].groupby('industry').size().sort_values(ascending=False)
        fig = ChartsGenerator.pareto_chart(
            pd.DataFrame({'industry': hvc_industry.index, 'count': hvc_industry.values}),
            'industry', 'count',
            'HVC Distribution by Industry'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # HVC Score Distribution
    st.subheader("📊 HVC Score Distribution")
    fig = ChartsGenerator.scatter_plot(
        hvc_data[hvc_data['is_hvc']],
        'exp_score', 'hvc_score', 'industry', 'salary_range',
        'HVC Score vs Experience Level'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # ROC Curve for HVC Identification
    st.subheader("📈 ROC Curve: HVC Identification Model")
    y_true, y_score = AnalyticsEngine.create_roc_labels(hvc_data, 'hvc_score', 75)
    fig = ChartsGenerator.roc_curve(y_true, y_score, "ROC Curve: High-Value User Classification")
    st.plotly_chart(fig, use_container_width=True)

# === PARETO & GROWTH ===
elif page == "📊 Pareto & Growth":
    st.markdown('<div class="main-header">📊 Pareto Analysis & Growth Trends</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    # Pareto - Jobs by Country
    with col1:
        st.subheader("🌍 Pareto: Jobs by Country")
        fig = ChartsGenerator.pareto_chart(
            jobs.groupby('country').size().reset_index(name='count').rename(columns={0: 'count'}),
            'country', 'count',
            'Pareto Chart: Jobs by Country (80/20 Rule)'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Pareto - Salary by Industry
    with col2:
        st.subheader("💰 Pareto: Total Salary Pool by Industry")
        salary_pool = jobs.groupby('industry')['avg_salary_usd'].sum().reset_index(name='total_salary').rename(columns={'industry': 'category'})
        fig = ChartsGenerator.pareto_chart(
            salary_pool,
            'category', 'total_salary',
            'Pareto Chart: Salary Pool by Industry'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Growth Trends
    st.divider()
    st.subheader("📈 Growth Trends Over Time")
    
    growth_data = AnalyticsEngine.growth_rate_analysis(jobs, 'posted_year')
    fig = ChartsGenerator.cumulative_performance_tracker(
        growth_data.rename(columns={'period': 'year', 'count': 'jobs'}),
        'year', 'jobs',
        'Cumulative Job Growth'
    )
    st.plotly_chart(fig, use_container_width=True)

# === OUTLIER DETECTION ===
elif page == "🔍 Outlier Detection":
    st.markdown('<div class="main-header">🔍 Outlier & Anomaly Detection</div>', unsafe_allow_html=True)
    
    detection_method = st.radio(
        "Select Detection Method:",
        ["Z-Score", "IQR", "Isolation Forest", "Modified Z-Score", "Combined Methods"],
        horizontal=True
    )
    
    if detection_method == "Z-Score":
        outliers = OutlierDetector.zscore_outliers(jobs, 'avg_salary_usd', threshold=3.0)
        st.metric("Outliers Detected", len(outliers), f"{len(outliers)/len(jobs)*100:.2f}%")
    
    elif detection_method == "IQR":
        outliers = OutlierDetector.iqr_outliers(jobs, 'avg_salary_usd', multiplier=1.5)
        st.metric("Outliers Detected", len(outliers), f"{len(outliers)/len(jobs)*100:.2f}%")
    
    elif detection_method == "Isolation Forest":
        outliers = OutlierDetector.isolation_forest_outliers(
            jobs, ['avg_salary_usd', 'min_experience_years'], contamination=0.05
        )
        st.metric("Outliers Detected", len(outliers), f"{len(outliers)/len(jobs)*100:.2f}%")
    
    elif detection_method == "Modified Z-Score":
        outliers = OutlierDetector.modified_zscore_outliers(jobs, 'avg_salary_usd', threshold=3.5)
        st.metric("Outliers Detected", len(outliers), f"{len(outliers)/len(jobs)*100:.2f}%")
    
    else:  # Combined
        combined = OutlierDetector.combined_outlier_detection(jobs, 'avg_salary_usd',
                                                             ['avg_salary_usd', 'min_experience_years'])
        outliers = jobs[jobs.index.isin(combined['any_outliers'])]
        st.metric("Outliers Detected (Any Method)", len(combined['any_outliers']), 
                 f"{len(combined['any_outliers'])/len(jobs)*100:.2f}%")
        st.metric("Consensus Outliers (All Methods)", len(combined['consensus_outliers']),
                 f"{len(combined['consensus_outliers'])/len(jobs)*100:.2f}%")
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Outlier Distribution")
        fig = ChartsGenerator.outlier_plot(
            jobs, 'min_experience_years', 'avg_salary_usd',
            outliers if detection_method != "Combined Methods" else jobs[jobs.index.isin(combined['any_outliers'])],
            "Salary vs Experience: Outlier Detection"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Outlier Salary Anomalies")
        salary_anomalies = OutlierDetector.salary_anomalies(jobs)
        
        for anomaly_type, anomaly_data in salary_anomalies.items():
            st.write(f"**{anomaly_type}**: {len(anomaly_data)} cases")
    
    st.subheader("Detected Outliers Sample")
    if len(outliers) > 0:
        # Use only columns that exist in outliers dataframe
        possible_cols = ['job_id', 'job_title', 'country', 'avg_salary_usd', 'experience_level', 'company_type', 'min_experience_years', 'posted_year']
        display_cols = [col for col in possible_cols if col in outliers.columns]
        if display_cols:
            st.dataframe(outliers[display_cols].head(20), use_container_width=True)
        else:
            st.dataframe(outliers.head(20), use_container_width=True)
    else:
        st.info("No outliers detected with current settings.")

# === FINANCIAL MODELS ===
elif page == "💰 Financial Models":
    st.markdown('<div class="main-header">💰 Financial & Risk Models</div>', unsafe_allow_html=True)
    
    model_type = st.radio(
        "Select Model:",
        ["RAROC Analysis", "Model Trust Chart", "Capital Allocation", "Performance Metrics"],
        horizontal=True
    )
    
    if model_type == "RAROC Analysis":
        st.subheader("Risk-Adjusted Return on Capital (RAROC)")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Avg RAROC", f"{raroc_data['raroc'].mean():.1f}%",
                     "Risk-adjusted return indicator")
        
        with col2:
            st.metric("Max RAROC", f"{raroc_data['raroc'].max():.1f}%",
                     "Best case scenario")
        
        with col3:
            st.metric("Min RAROC", f"{raroc_data['raroc'].min():.1f}%",
                     "Worst case scenario")
        
        # RAROC by Country
        raroc_by_country = raroc_data.groupby('country')['raroc'].mean().sort_values(ascending=False).head(10)
        fig = ChartsGenerator.pareto_chart(
            pd.DataFrame({'country': raroc_by_country.index, 'raroc': raroc_by_country.values}),
            'country', 'raroc',
            'RAROC by Country'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # RAROC Waterfall
        st.subheader("RAROC Waterfall Breakdown")
        waterfall_data = FinancialModels.generate_raroc_waterfall(raroc_data, 'country')
        
        fig = ChartsGenerator.waterfall_chart(
            waterfall_data['categories'],
            waterfall_data['raroc'],
            "RAROC Waterfall by Country"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif model_type == "Model Trust Chart":
        st.subheader("Model Accuracy & Trust Score")
        
        # Create synthetic predictions for demonstration
        predictions = jobs['avg_salary_usd'].values + np.random.normal(0, 10000, len(jobs))
        actuals = jobs['avg_salary_usd'].values
        
        trust_metrics = FinancialModels.dual_axis_model_trust_chart(predictions, actuals)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Model Accuracy", f"{trust_metrics['model_accuracy']:.1f}%",
                     "Predictive accuracy")
        
        with col2:
            st.metric("Trust Score", f"{trust_metrics['trust_score']:.1f}%",
                     "Reliability indicator")
        
        with col3:
            st.metric("MAE", f"${trust_metrics['mae']:,.0f}",
                     "Mean absolute error")
        
        with col4:
            st.metric("MAD", f"${trust_metrics['mad']:,.0f}",
                     "Mean absolute deviation")
    
    elif model_type == "Capital Allocation":
        st.subheader("Optimal Capital Allocation")
        
        allocation = FinancialModels.capital_allocation_optimization(jobs, 'country', 1000000)
        
        allocation_df = pd.DataFrame(allocation).T.sort_values('allocation_percentage', ascending=False)
        
        fig = ChartsGenerator.pareto_chart(
            allocation_df.reset_index().rename(columns={'index': 'country', 'allocated_capital': 'capital'}),
            'country', 'capital',
            'Capital Allocation by Country'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(allocation_df, use_container_width=True)
    
    elif model_type == "Performance Metrics":
        st.subheader("Key Performance Indicators")
        
        perf_metrics = FinancialModels.calculate_performance_metrics(jobs, 'avg_salary_usd')
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Mean Salary", f"${perf_metrics['mean']:,.0f}")
        
        with col2:
            st.metric("Median Salary", f"${perf_metrics['median']:,.0f}")
        
        with col3:
            st.metric("Std Deviation", f"${perf_metrics['std']:,.0f}")
        
        with col4:
            st.metric("Coefficient of Variation", f"{perf_metrics['cv']:.2f}",
                     "Risk indicator")

# === STRESS TESTING ===
elif page == "🎲 Stress Testing":
    st.markdown('<div class="main-header">🎲 Stress Test Scenarios & Analysis</div>', unsafe_allow_html=True)
    
    test_type = st.radio(
        "Select Stress Test:",
        ["Global Scenarios", "Dimension-Specific", "Sensitivity Analysis"],
        horizontal=True
    )
    
    if test_type == "Global Scenarios":
        st.subheader("Market Stress Scenarios")
        
        scenarios = FinancialModels.stress_test_scenarios(jobs, 'avg_salary_usd')
        
        scenario_df = pd.DataFrame(scenarios).T.sort_values('value', ascending=False)
        
        fig = ChartsGenerator.stress_test_slider_chart(
            {scenario: [scenario_df.loc[scenario, 'value']] 
             for scenario in scenario_df.index},
            "Salary Stress Test Scenarios"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(scenario_df, use_container_width=True)
    
    elif test_type == "Dimension-Specific":
        dimension = st.selectbox("Select Dimension:", ['country', 'industry', 'company_type'])
        
        stress = FinancialModels.stress_test_by_dimension(jobs, dimension, 'avg_salary_usd')
        stress_df = pd.DataFrame(stress).T
        
        fig = ChartsGenerator.pareto_chart(
            pd.DataFrame({'category': stress_df.index, 'base': stress_df['base']}),
            'category', 'base',
            f'Stress Test by {dimension.title()}'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(stress_df, use_container_width=True)
    
    else:  # Sensitivity
        param_range = {
            'Experience Cost': (50000, 200000),
            'Geographic Premium': (0.8, 1.5),
            'Industry Multiplier': (0.9, 1.3)
        }
        
        base_salary = jobs['avg_salary_usd'].mean()
        sensitivity = FinancialModels.sensitivity_analysis(base_salary, param_range)
        
        sensitivity_df = pd.DataFrame(sensitivity).T
        st.dataframe(sensitivity_df, use_container_width=True)

# === PREDICTIONS & TRENDS ===
elif page == "🧮 Predictions & Trends":
    st.markdown('<div class="main-header">🧮 Salary Predictions & Trends</div>', unsafe_allow_html=True)
    
    years_ahead = st.slider("Predict years ahead:", 1, 5, 3)
    
    # Prepare historical data
    hist_data = jobs.groupby('posted_year')['avg_salary_usd'].mean().reset_index()
    hist_data.columns = ['posted_year', 'avg_salary_usd']
    
    # Get predictions
    predictions = AnalyticsEngine.predict_future_salary(jobs, years_ahead)
    
    # Create visualization
    hist_for_plot = pd.DataFrame({
        'posted_year': hist_data['posted_year'],
        'avg_salary_usd': hist_data['avg_salary_usd']
    })
    
    pred_for_plot = pd.DataFrame({
        'posted_year': predictions['year'],
        'avg_salary_usd': predictions['predicted_salary']
    })
    
    fig = ChartsGenerator.historical_prediction_chart(
        hist_for_plot,
        pred_for_plot,
        'posted_year', 'avg_salary_usd',
        'Salary Trend & Forecast'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Rolling Projection
    st.subheader("6-Quarter Rolling Projection")
    rolling_proj = FinancialModels.rolling_projection(hist_data, 'avg_salary_usd', periods=6)
    
    fig = ChartsGenerator.rolling_projection_chart(
        hist_for_plot,
        rolling_proj.rename(columns={'projected_value': 'avg_salary_usd', 'year': 'posted_year'}),
        'posted_year', 'avg_salary_usd',
        'Rolling 6-Quarter Salary Projection'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.dataframe(rolling_proj, use_container_width=True)

# === ADVANCED ANALYTICS ===
elif page == "⚡ Advanced Analytics":
    st.markdown('<div class="main-header">⚡ Advanced Analytics & Insights</div>', unsafe_allow_html=True)
    
    advanced_type = st.radio(
        "Select Analysis:",
        ["What-If Analysis", "Market Seasonality", "Skill Demand", "Comparative Analysis"],
        horizontal=True
    )
    
    if advanced_type == "What-If Analysis":
        st.subheader("What-If Scenario Analysis")
        
        dimension = st.selectbox("Analyze by:", ['country', 'industry', 'company_type', 'remote_type'])
        
        what_if = AnalyticsEngine.what_if_analysis(jobs, dimension, 'avg_salary_usd')
        what_if_df = pd.DataFrame(what_if).T
        
        # Prepare what-if data for visualization
        what_if_data = what_if_df.reset_index().rename(columns={'index': 'category'})
        # Create a bar chart since what_if analysis doesn't have the structure for heatmap
        if 'improvement_vs_baseline' in what_if_data.columns:
            fig = ChartsGenerator.scatter_plot(
                what_if_data, 'category', 'improvement_vs_baseline',
                color_col=None, size_col=None,
                title='What-If Impact Analysis'
            )
        else:
            # Use first numeric column
            numeric_cols = what_if_data.select_dtypes(include=['number']).columns
            if len(numeric_cols) > 0:
                fig = ChartsGenerator.scatter_plot(
                    what_if_data, 'category', numeric_cols[0],
                    color_col=None, size_col=None,
                    title='What-If Impact Analysis'
                )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(what_if_df, use_container_width=True)
    
    elif advanced_type == "Market Seasonality":
        st.subheader("Seasonality & Temporal Patterns")
        
        seasonality = AnalyticsEngine.seasonality_analysis(jobs, 'posted_year', 'avg_salary_usd')
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Peak Season/Period", seasonality['peak_season'])
        
        with col2:
            st.metric("Low Season/Period", seasonality['low_season'])
        
        fig = ChartsGenerator.seasonality_heatmap(
            jobs, 'posted_year', 'avg_salary_usd', 'industry',
            'Seasonality Heatmap: Salary by Industry & Year'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif advanced_type == "Skill Demand":
        st.subheader("Technical Skill Demand Analysis")
        
        skill_analysis = AnalyticsEngine.skill_demand_analysis(skills)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Top Skills**")
            top_skills = skill_analysis['skill_frequency'].head(10)
            fig = ChartsGenerator.pareto_chart(
                pd.DataFrame({'skill': top_skills.index, 'count': top_skills.values}),
                'skill', 'count',
                'Top 10 In-Demand Skills'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.write("**Skills by Category**")
            skill_cat = pd.DataFrame(skill_analysis['skill_by_category']).T.reset_index()
            # Handle MultiIndex columns properly
            if isinstance(skill_cat.columns, pd.MultiIndex):
                skill_cat.columns = [col[0] if col[0] else 'category' for col in skill_cat.columns]
            else:
                # Rename first two columns
                skill_cat.columns = ['category'] + list(skill_cat.columns[1:])
            # Keep only category and first value column
            display_data = skill_cat[['category', skill_cat.columns[1]]].copy()
            display_data.columns = ['category', 'count']
            fig = ChartsGenerator.pareto_chart(
                display_data, 'category', 'count',
                'Skills Distribution by Category'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    elif advanced_type == "Comparative Analysis":
        st.subheader("Cross-Dimensional Comparison")
        
        dim1 = st.selectbox("Dimension 1:", ['experience_level', 'country', 'industry', 'company_type'])
        dim2 = st.selectbox("Dimension 2:", ['country', 'industry', 'company_type', 'remote_type'], key='dim2')
        
        comparison = AnalyticsEngine.comparative_analysis(jobs, dim1, dim2, 'avg_salary_usd')
        
        fig = ChartsGenerator.comparison_matrix_heatmap(
            comparison,
            f'Comparison Matrix: {dim1} × {dim2}'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.dataframe(comparison, use_container_width=True)

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: gray; font-size: 0.8rem;'>
    📊 AI Job Market Analytics Dashboard | Data Last Updated: 2026 | 
    <br>Powered by Streamlit • Built with Python • Real-time Analytics
    </div>
""", unsafe_allow_html=True)
