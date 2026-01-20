"""
Analytics Engine Module
Advanced analytics including outlier detection, predictions, and ROC curves
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from scipy import stats
import warnings
warnings.filterwarnings('ignore')


class AnalyticsEngine:
    """Advanced analytics and predictions"""
    
    @staticmethod
    def identify_outliers_zscore(data: pd.DataFrame, column: str, threshold: float = 3.0) -> pd.DataFrame:
        """Identify outliers using Z-score method"""
        z_scores = np.abs(stats.zscore(data[column].dropna()))
        outliers = data[z_scores > threshold]
        return outliers
    
    @staticmethod
    def identify_outliers_isolation_forest(data: pd.DataFrame, features: list, 
                                          contamination: float = 0.05) -> pd.DataFrame:
        """Identify outliers using Isolation Forest"""
        df = data[features].dropna()
        
        if len(df) == 0:
            return pd.DataFrame()
        
        iso_forest = IsolationForest(contamination=contamination, random_state=42)
        predictions = iso_forest.fit_predict(df)
        outliers = df[predictions == -1]
        
        return outliers
    
    @staticmethod
    def identify_outliers_iqr(data: pd.DataFrame, column: str, multiplier: float = 1.5) -> pd.DataFrame:
        """Identify outliers using IQR method"""
        Q1 = data[column].quantile(0.25)
        Q3 = data[column].quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - multiplier * IQR
        upper_bound = Q3 + multiplier * IQR
        
        outliers = data[(data[column] < lower_bound) | (data[column] > upper_bound)]
        
        return outliers
    
    @staticmethod
    def salary_gap_analysis(data: pd.DataFrame) -> dict:
        """Analyze salary gaps across dimensions"""
        
        analysis = {
            'gap_by_experience': {},
            'gap_by_country': {},
            'gap_by_industry': {},
            'gap_by_company_type': {},
            'gap_by_remote': {}
        }
        
        # Gap by experience level
        exp_groups = data.groupby('experience_level')['avg_salary_usd'].agg(['mean', 'median', 'std'])
        analysis['gap_by_experience'] = exp_groups.to_dict()
        
        # Gap by country
        country_groups = data.groupby('country')['avg_salary_usd'].agg(['mean', 'count'])
        country_groups['gap_from_global_avg'] = country_groups['mean'] - data['avg_salary_usd'].mean()
        analysis['gap_by_country'] = country_groups.to_dict()
        
        # Gap by industry
        industry_groups = data.groupby('industry')['avg_salary_usd'].agg(['mean', 'count'])
        industry_groups['gap_from_global_avg'] = industry_groups['mean'] - data['avg_salary_usd'].mean()
        analysis['gap_by_industry'] = industry_groups.to_dict()
        
        # Gap by company type
        company_groups = data.groupby('company_type')['avg_salary_usd'].agg(['mean', 'count'])
        company_groups['gap_from_global_avg'] = company_groups['mean'] - data['avg_salary_usd'].mean()
        analysis['gap_by_company_type'] = company_groups.to_dict()
        
        # Gap by remote type
        remote_groups = data.groupby('remote_type')['avg_salary_usd'].agg(['mean', 'count'])
        remote_groups['gap_from_global_avg'] = remote_groups['mean'] - data['avg_salary_usd'].mean()
        analysis['gap_by_remote'] = remote_groups.to_dict()
        
        return analysis
    
    @staticmethod
    def skill_demand_analysis(skills_data: pd.DataFrame) -> dict:
        """Analyze skill demand patterns"""
        
        analysis = {
            'skill_frequency': skills_data['skill'].value_counts().head(20),
            'skill_by_category': skills_data.groupby('skill_category')['skill'].count(),
            'proficiency_distribution': skills_data['skill_level'].value_counts(),
            'top_skills_by_category': {}
        }
        
        # Top skills by category
        for category in skills_data['skill_category'].unique():
            top_skills = skills_data[skills_data['skill_category'] == category]['skill'].value_counts().head(5)
            analysis['top_skills_by_category'][category] = top_skills.to_dict()
        
        return analysis
    
    @staticmethod
    def hvc_identification(data: pd.DataFrame, features: list = None) -> pd.DataFrame:
        """
        Identify High-Value Customer (HVC) based on multiple factors
        High value: Senior level, Tech/Finance industry, high salary, remote-capable
        """
        
        if features is None:
            features = ['experience_level', 'industry', 'avg_salary_usd', 'remote_type']
        
        # Create scoring system
        data_copy = data.copy()
        data_copy['hvc_score'] = 0
        
        # Experience level score
        experience_map = {'Entry': 1, 'Mid': 2, 'Senior': 3}
        data_copy['exp_score'] = data_copy['experience_level'].map(experience_map).fillna(1)
        data_copy['hvc_score'] += data_copy['exp_score'] * 25
        
        # Industry score (Finance, Tech get higher scores)
        industry_map = {'Finance': 3, 'Tech': 3, 'Healthcare': 2, 'Education': 1, 'Retail': 1}
        data_copy['ind_score'] = data_copy['industry'].map(industry_map).fillna(1)
        data_copy['hvc_score'] += data_copy['ind_score'] * 20
        
        # Salary score (normalized)
        salary_norm = (data_copy['avg_salary_usd'] - data_copy['avg_salary_usd'].min()) / \
                      (data_copy['avg_salary_usd'].max() - data_copy['avg_salary_usd'].min())
        data_copy['hvc_score'] += salary_norm * 30
        
        # Remote flexibility score
        remote_map = {'Remote': 3, 'Hybrid': 2, 'Onsite': 1}
        data_copy['rem_score'] = data_copy['remote_type'].map(remote_map).fillna(1)
        data_copy['hvc_score'] += data_copy['rem_score'] * 15
        
        # Company preference (MNC > Research Lab > Startup)
        company_map = {'MNC': 3, 'Research Lab': 2, 'Startup': 1}
        data_copy['comp_score'] = data_copy['company_type'].map(company_map).fillna(1)
        data_copy['hvc_score'] += data_copy['comp_score'] * 10
        
        # Normalize score to 0-100
        data_copy['hvc_score'] = (data_copy['hvc_score'] / 100) * 100
        
        # Classify as HVC if score > 75th percentile
        hvc_threshold = data_copy['hvc_score'].quantile(0.75)
        data_copy['is_hvc'] = data_copy['hvc_score'] >= hvc_threshold
        
        return data_copy
    
    @staticmethod
    def market_concentration_analysis(data: pd.DataFrame) -> dict:
        """Analyze market concentration risks"""
        
        analysis = {
            'country_concentration': {},
            'industry_concentration': {},
            'company_type_concentration': {}
        }
        
        # Country concentration
        country_dist = data['country'].value_counts() / len(data)
        analysis['country_concentration'] = {
            'distribution': country_dist.to_dict(),
            'hhi': (country_dist ** 2).sum(),  # Herfindahl-Hirschman Index
            'top_3_share': country_dist.head(3).sum()
        }
        
        # Industry concentration
        industry_dist = data['industry'].value_counts() / len(data)
        analysis['industry_concentration'] = {
            'distribution': industry_dist.to_dict(),
            'hhi': (industry_dist ** 2).sum(),
            'top_3_share': industry_dist.head(3).sum()
        }
        
        # Company type concentration
        company_dist = data['company_type'].value_counts() / len(data)
        analysis['company_type_concentration'] = {
            'distribution': company_dist.to_dict(),
            'hhi': (company_dist ** 2).sum(),
            'top_3_share': company_dist.head(3).sum()
        }
        
        return analysis
    
    @staticmethod
    def predict_future_salary(historical_data: pd.DataFrame, years_ahead: int = 3) -> pd.DataFrame:
        """Predict future salary trends using linear regression"""
        
        # Prepare data
        hist_agg = historical_data.groupby('posted_year')['avg_salary_usd'].mean().reset_index()
        hist_agg = hist_agg.sort_values('posted_year')
        
        if len(hist_agg) < 2:
            return pd.DataFrame()
        
        # Fit linear model
        X = hist_agg['posted_year'].values.reshape(-1, 1)
        y = hist_agg['avg_salary_usd'].values
        
        model = LinearRegression()
        model.fit(X, y)
        
        # Predict future years - ensure max_year is an integer
        max_year = int(hist_agg['posted_year'].max())
        future_years = np.arange(max_year + 1, 
                                max_year + years_ahead + 1).reshape(-1, 1)
        future_salaries = model.predict(future_years)
        
        # Calculate confidence intervals (±10% for demonstration)
        future_salaries_df = pd.DataFrame({
            'year': future_years.flatten(),
            'predicted_salary': future_salaries,
            'lower_bound': future_salaries * 0.9,
            'upper_bound': future_salaries * 1.1
        })
        
        return future_salaries_df
    
    @staticmethod
    def create_roc_labels(data: pd.DataFrame, hvc_score_col: str = 'hvc_score', 
                         threshold: float = 75) -> tuple:
        """Create binary labels for ROC curve"""
        
        y_true = (data[hvc_score_col] >= threshold).astype(int).values
        y_score = data[hvc_score_col].values / 100  # Normalize to 0-1
        
        return y_true, y_score
    
    @staticmethod
    def growth_rate_analysis(data: pd.DataFrame, group_by: str = 'posted_year') -> pd.DataFrame:
        """Calculate growth rates"""
        
        growth = data.groupby(group_by).size()
        growth_rate = growth.pct_change() * 100
        
        result = pd.DataFrame({
            'period': growth.index,
            'count': growth.values,
            'growth_rate': [0] + growth_rate.values[1:].tolist()
        })
        
        return result
    
    @staticmethod
    def seasonality_analysis(data: pd.DataFrame, date_col: str, value_col: str) -> dict:
        """Analyze seasonality patterns"""
        
        # If date column exists, extract month
        if date_col in data.columns:
            try:
                data[date_col] = pd.to_datetime(data[date_col])
                data['month'] = data[date_col].dt.month
                seasonality = data.groupby('month')[value_col].agg(['mean', 'std', 'count'])
            except:
                seasonality = data.groupby('posted_year')[value_col].agg(['mean', 'std', 'count'])
        else:
            seasonality = data.groupby('posted_year')[value_col].agg(['mean', 'std', 'count'])
        
        return {
            'seasonality_data': seasonality.to_dict(),
            'peak_season': seasonality['mean'].idxmax(),
            'low_season': seasonality['mean'].idxmin()
        }
    
    @staticmethod
    def comparative_analysis(data: pd.DataFrame, dimension1: str, dimension2: str,
                            metric: str = 'avg_salary_usd') -> pd.DataFrame:
        """Create comparison matrix across two dimensions"""
        
        comparison = data.pivot_table(values=metric, index=dimension1, 
                                      columns=dimension2, aggfunc='mean')
        
        return comparison
    
    @staticmethod
    def what_if_analysis(data: pd.DataFrame, dimension: str, 
                        metric: str = 'avg_salary_usd') -> dict:
        """Perform what-if analysis"""
        
        base_metric = data[metric].mean()
        
        analysis = {}
        for category in data[dimension].unique():
            subset = data[data[dimension] == category]
            category_metric = subset[metric].mean()
            improvement = ((category_metric - base_metric) / base_metric * 100) if base_metric != 0 else 0
            
            analysis[category] = {
                'current_value': category_metric,
                'improvement_vs_baseline': improvement,
                'count': len(subset),
                'percentage_of_total': len(subset) / len(data) * 100
            }
        
        return analysis
    
    @staticmethod
    def predictive_model_performance(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
        """Calculate model performance metrics"""
        
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
        
        metrics = {
            'accuracy': accuracy_score(y_true, (y_pred > 0.5).astype(int)),
            'precision': precision_score(y_true, (y_pred > 0.5).astype(int), zero_division=0),
            'recall': recall_score(y_true, (y_pred > 0.5).astype(int), zero_division=0),
            'f1_score': f1_score(y_true, (y_pred > 0.5).astype(int), zero_division=0),
            'roc_auc': roc_auc_score(y_true, y_pred)
        }
        
        return metrics
