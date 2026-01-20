"""
Data Loader and Preprocessor
Handles all data loading, cleaning, and preprocessing operations
"""

import pandas as pd
import numpy as np
from pathlib import Path
import logging
from typing import Dict, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataLoader:
    """Load and preprocess AI jobs dataset"""
    
    def __init__(self, data_dir: str = "."):
        """
        Initialize data loader
        Args:
            data_dir: Directory containing CSV files
        """
        self.data_dir = Path(data_dir)
        self.ai_jobs = None
        self.country_trends = None
        self.skills_demand = None
        self.job_mapping = None
        self.data_dict = None
        
    def load_all_data(self) -> Dict:
        """Load all dataset files"""
        logger.info("Loading all datasets...")
        
        try:
            self.ai_jobs = pd.read_csv(self.data_dir / "ai_jobs.csv")
            self.country_trends = pd.read_csv(self.data_dir / "country_ai_trends.csv")
            self.skills_demand = pd.read_csv(self.data_dir / "skills_demand.csv")
            self.job_mapping = pd.read_csv(self.data_dir / "job_title_mapping.csv")
            self.data_dict = pd.read_csv(self.data_dir / "data_dictionary.csv")
            
            logger.info(f"✓ AI Jobs: {len(self.ai_jobs)} records")
            logger.info(f"✓ Country Trends: {len(self.country_trends)} records")
            logger.info(f"✓ Skills Demand: {len(self.skills_demand)} records")
            
            return {
                'ai_jobs': self.ai_jobs,
                'country_trends': self.country_trends,
                'skills_demand': self.skills_demand,
                'job_mapping': self.job_mapping
            }
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            raise
    
    def preprocess_ai_jobs(self) -> pd.DataFrame:
        """Clean and preprocess AI jobs data"""
        df = self.ai_jobs.copy()
        
        # Convert data types
        df['posted_year'] = df['posted_year'].astype(int)
        df['min_experience_years'] = df['min_experience_years'].astype(int)
        
        # Calculate average salary
        df['avg_salary_usd'] = (df['salary_min_usd'] + df['salary_max_usd']) / 2
        df['salary_range'] = df['salary_max_usd'] - df['salary_min_usd']
        
        # Add salary categories
        df['salary_category'] = pd.cut(df['avg_salary_usd'], 
                                        bins=[0, 70000, 100000, 130000, 180000],
                                        labels=['Entry', 'Mid', 'Senior', 'Executive'])
        
        # Ensure no null values in key columns
        df = df.dropna(subset=['country', 'avg_salary_usd'])
        
        logger.info(f"Preprocessing complete: {len(df)} valid records")
        return df
    
    def preprocess_skills(self) -> pd.DataFrame:
        """Clean and preprocess skills demand data"""
        df = self.skills_demand.copy()
        
        # Ensure data types
        if 'job_id' in df.columns:
            df['job_id'] = df['job_id'].astype(str).str[:11]
        
        # Remove duplicates
        df = df.drop_duplicates(subset=['job_id', 'skill'])
        
        logger.info(f"Skills preprocessed: {len(df)} skill records")
        return df
    
    def merge_job_skills(self) -> pd.DataFrame:
        """Merge jobs and skills data"""
        jobs = self.preprocess_ai_jobs()
        skills = self.preprocess_skills()
        
        # Clean job_id for merge
        jobs['job_id_clean'] = jobs['job_id'].astype(str).str[:11]
        skills['job_id_clean'] = skills['job_id'].astype(str).str[:11]
        
        merged = jobs.merge(skills, on='job_id_clean', how='left')
        
        logger.info(f"Merge complete: {len(merged)} job-skill records")
        return merged
    
    def create_aggregated_metrics(self) -> Dict:
        """Create key aggregated metrics"""
        jobs = self.preprocess_ai_jobs()
        
        metrics = {
            'salary_by_experience': jobs.groupby('experience_level')['avg_salary_usd'].agg(['mean', 'median', 'std', 'count']),
            'salary_by_country': jobs.groupby('country')['avg_salary_usd'].agg(['mean', 'count']),
            'salary_by_industry': jobs.groupby('industry')['avg_salary_usd'].agg(['mean', 'count']),
            'salary_by_company_type': jobs.groupby('company_type')['avg_salary_usd'].agg(['mean', 'count']),
            'salary_by_remote': jobs.groupby('remote_type')['avg_salary_usd'].agg(['mean', 'count']),
            'job_volume_by_year': jobs['posted_year'].value_counts().sort_index(),
            'job_titles': jobs['job_title'].value_counts().head(10),
            'industries': jobs['industry'].value_counts(),
            'countries': jobs['country'].value_counts(),
            'remote_types': jobs['remote_type'].value_counts(),
        }
        
        return metrics
    
    def get_outliers(self, df: pd.DataFrame, column: str, threshold: float = 3.0) -> pd.DataFrame:
        """Identify outliers using z-score method"""
        z_scores = np.abs((df[column] - df[column].mean()) / df[column].std())
        return df[z_scores > threshold]
    
    def get_time_series_data(self) -> pd.DataFrame:
        """Get time series data for trend analysis"""
        jobs = self.preprocess_ai_jobs()
        
        time_series = jobs.groupby('posted_year').agg({
            'job_id': 'count',
            'avg_salary_usd': ['mean', 'median'],
            'min_experience_years': 'mean'
        }).reset_index()
        
        time_series.columns = ['year', 'job_count', 'avg_salary', 'median_salary', 'avg_experience']
        
        return time_series


def load_data(data_dir: str = ".") -> Dict:
    """Convenience function to load all data"""
    loader = DataLoader(data_dir)
    return loader.load_all_data()


def get_preprocessed_jobs(data_dir: str = ".") -> pd.DataFrame:
    """Convenience function to get preprocessed jobs"""
    loader = DataLoader(data_dir)
    loader.load_all_data()
    return loader.preprocess_ai_jobs()


def get_preprocessed_skills(data_dir: str = ".") -> pd.DataFrame:
    """Convenience function to get preprocessed skills"""
    loader = DataLoader(data_dir)
    loader.load_all_data()
    return loader.preprocess_skills()
