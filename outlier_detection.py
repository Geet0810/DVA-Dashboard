"""
Outlier Detection Module
Multiple methods for identifying anomalies in the dataset
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from scipy import stats


class OutlierDetector:
    """Detect outliers using multiple methods"""
    
    @staticmethod
    def zscore_outliers(data: pd.DataFrame, column: str, threshold: float = 3.0) -> pd.DataFrame:
        """
        Detect outliers using Z-score method
        
        Z-score = (value - mean) / std
        Typical threshold: 2.5 (98.8%) or 3.0 (99.7%)
        """
        
        z_scores = np.abs(stats.zscore(data[column].dropna()))
        outlier_indices = z_scores > threshold
        
        outliers = data[data.index.isin(data[data[column].notna()].index[outlier_indices])]
        
        return outliers
    
    @staticmethod
    def iqr_outliers(data: pd.DataFrame, column: str, multiplier: float = 1.5) -> pd.DataFrame:
        """
        Detect outliers using Interquartile Range (IQR) method
        
        IQR = Q3 - Q1
        Lower Bound = Q1 - multiplier * IQR
        Upper Bound = Q3 + multiplier * IQR
        
        Default multiplier 1.5 is standard, 3.0 for more extreme outliers
        """
        
        Q1 = data[column].quantile(0.25)
        Q3 = data[column].quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - multiplier * IQR
        upper_bound = Q3 + multiplier * IQR
        
        outliers = data[(data[column] < lower_bound) | (data[column] > upper_bound)]
        
        return outliers
    
    @staticmethod
    def isolation_forest_outliers(data: pd.DataFrame, features: list,
                                 contamination: float = 0.05) -> pd.DataFrame:
        """
        Detect outliers using Isolation Forest
        
        Isolation Forest is effective for high-dimensional data
        
        contamination: Expected proportion of outliers (0-1)
        """
        
        # Handle missing values
        df_clean = data[features].dropna()
        
        if len(df_clean) == 0 or len(features) == 0:
            return pd.DataFrame()
        
        # Standardize features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(df_clean)
        
        # Fit Isolation Forest
        iso_forest = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        
        predictions = iso_forest.fit_predict(X_scaled)
        
        # Get outliers (-1 indicates outliers)
        outliers = df_clean[predictions == -1]
        
        return outliers
    
    @staticmethod
    def modified_zscore_outliers(data: pd.DataFrame, column: str, threshold: float = 3.5) -> pd.DataFrame:
        """
        Detect outliers using Modified Z-score (more robust than standard Z-score)
        
        Uses median absolute deviation instead of standard deviation
        More resistant to extreme values
        """
        
        median = data[column].median()
        mad = np.median(np.abs(data[column] - median))
        
        # Avoid division by zero
        if mad == 0:
            return pd.DataFrame()
        
        modified_z_scores = 0.6745 * (data[column] - median) / mad
        
        outliers = data[np.abs(modified_z_scores) > threshold]
        
        return outliers
    
    @staticmethod
    def local_outlier_factor_detection(data: pd.DataFrame, features: list,
                                      n_neighbors: int = 20) -> pd.DataFrame:
        """
        Detect outliers using Local Outlier Factor
        
        Identifies points that are locally less dense than neighbors
        """
        
        try:
            from sklearn.neighbors import LocalOutlierFactor
        except ImportError:
            return pd.DataFrame()
        
        # Handle missing values
        df_clean = data[features].dropna()
        
        if len(df_clean) < n_neighbors + 1:
            return pd.DataFrame()
        
        # Standardize
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(df_clean)
        
        # Fit LOF
        lof = LocalOutlierFactor(n_neighbors=n_neighbors)
        predictions = lof.fit_predict(X_scaled)
        
        # Get outliers
        outliers = df_clean[predictions == -1]
        
        return outliers
    
    @staticmethod
    def multivariate_outliers(data: pd.DataFrame, features: list) -> pd.DataFrame:
        """
        Detect multivariate outliers using Mahalanobis distance
        
        Considers correlations between variables
        """
        
        # Handle missing values
        df_clean = data[features].dropna()
        
        if len(df_clean) < len(features):
            return pd.DataFrame()
        
        # Calculate mean and covariance
        mean = df_clean.mean()
        cov = df_clean.cov()
        
        # Calculate Mahalanobis distance
        try:
            inv_cov = np.linalg.inv(cov)
            diff = df_clean - mean
            mahal_dist = np.sqrt(np.sum(diff @ inv_cov * diff, axis=1))
            
            # Threshold based on chi-square distribution
            threshold = np.sqrt(stats.chi2.ppf(0.99, df=len(features)))
            
            outliers = df_clean[mahal_dist > threshold]
        except:
            return pd.DataFrame()
        
        return outliers
    
    @staticmethod
    def dbscan_outliers(data: pd.DataFrame, features: list,
                       eps: float = 0.5, min_samples: int = 5) -> pd.DataFrame:
        """
        Detect outliers using DBSCAN clustering
        
        Points not assigned to any cluster are outliers
        """
        
        try:
            from sklearn.cluster import DBSCAN
        except ImportError:
            return pd.DataFrame()
        
        # Handle missing values
        df_clean = data[features].dropna()
        
        if len(df_clean) == 0:
            return pd.DataFrame()
        
        # Standardize
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(df_clean)
        
        # Fit DBSCAN
        dbscan = DBSCAN(eps=eps, min_samples=min_samples)
        labels = dbscan.fit_predict(X_scaled)
        
        # Points labeled as -1 are outliers
        outliers = df_clean[labels == -1]
        
        return outliers
    
    @staticmethod
    def combined_outlier_detection(data: pd.DataFrame, column: str,
                                  features: list = None) -> dict:
        """
        Combine multiple outlier detection methods
        
        Returns intersection and union of all methods
        """
        
        outlier_sets = {}
        
        # Z-score method
        outlier_sets['zscore'] = set(OutlierDetector.zscore_outliers(data, column).index)
        
        # IQR method
        outlier_sets['iqr'] = set(OutlierDetector.iqr_outliers(data, column).index)
        
        # Modified Z-score
        outlier_sets['modified_zscore'] = set(OutlierDetector.modified_zscore_outliers(data, column).index)
        
        # If features provided, use multivariate methods
        if features:
            outlier_sets['isolation_forest'] = set(OutlierDetector.isolation_forest_outliers(
                data, features, contamination=0.05).index)
            outlier_sets['local_outlier_factor'] = set(OutlierDetector.local_outlier_factor_detection(
                data, features, n_neighbors=20).index)
        
        # Calculate intersections and unions
        all_outliers = set()
        for outlier_set in outlier_sets.values():
            all_outliers.update(outlier_set)
        
        intersection = set.intersection(*outlier_sets.values()) if outlier_sets else set()
        
        return {
            'method_results': {method: list(idx) for method, idx in outlier_sets.items()},
            'consensus_outliers': list(intersection),  # Flagged by all methods
            'any_outliers': list(all_outliers),        # Flagged by any method
            'outlier_count': {method: len(idx) for method, idx in outlier_sets.items()}
        }
    
    @staticmethod
    def salary_anomalies(data: pd.DataFrame) -> dict:
        """
        Detect salary-specific anomalies
        """
        
        anomalies = {}
        
        # High salary with low experience
        anomalies['high_salary_low_exp'] = data[
            (data['avg_salary_usd'] > data['avg_salary_usd'].quantile(0.75)) &
            (data['min_experience_years'] <= 1)
        ]
        
        # Low salary with high experience
        anomalies['low_salary_high_exp'] = data[
            (data['avg_salary_usd'] < data['avg_salary_usd'].quantile(0.25)) &
            (data['min_experience_years'] >= 5)
        ]
        
        # Extreme salary ranges
        data['salary_range_pct'] = ((data['salary_max_usd'] - data['salary_min_usd']) / 
                                    data['salary_min_usd'] * 100)
        anomalies['extreme_salary_range'] = data[
            data['salary_range_pct'] > data['salary_range_pct'].quantile(0.95)
        ]
        
        return anomalies
    
    @staticmethod
    def geographic_anomalies(data: pd.DataFrame) -> dict:
        """
        Detect geographic salary anomalies
        """
        
        anomalies = {}
        
        # Jobs in expensive cities with low salaries
        for country in data['country'].unique():
            country_data = data[data['country'] == country]
            country_avg = country_data['avg_salary_usd'].mean()
            
            low_salary_jobs = country_data[country_data['avg_salary_usd'] < country_avg * 0.5]
            
            if len(low_salary_jobs) > 0:
                anomalies[f'{country}_low_salary'] = low_salary_jobs
        
        return anomalies
    
    @staticmethod
    def skill_anomalies(skills_data: pd.DataFrame) -> dict:
        """
        Detect skill-specific anomalies
        """
        
        anomalies = {}
        
        # Rare skills combinations
        skills_per_job = skills_data.groupby('job_id').size()
        
        # Jobs requiring unusually many or few skills
        anomalies['many_skills'] = skills_data[
            skills_data['job_id'].isin(skills_per_job[skills_per_job > 
                                       skills_per_job.quantile(0.95)].index)
        ]
        
        anomalies['few_skills'] = skills_data[
            skills_data['job_id'].isin(skills_per_job[skills_per_job < 2].index)
        ]
        
        # Unusual skill level combinations
        anomalies['high_level_requirement'] = skills_data[
            skills_data['skill_level'] == 'Advanced'
        ]
        
        return anomalies
