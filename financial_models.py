"""
Financial Models Module
RAROC, Dual-Axis Model Trust, Stress Testing, SHAP, and Rolling Projections
"""

import pandas as pd
import numpy as np
from scipy.stats import norm
import warnings
warnings.filterwarnings('ignore')


class FinancialModels:
    """Financial analysis and risk models"""
    
    @staticmethod
    def calculate_raroc(data: pd.DataFrame, 
                       income_col: str = 'avg_salary_usd',
                       cost_col: str = None,
                       risk_weight: float = 0.08) -> pd.DataFrame:
        """
        Calculate Risk-Adjusted Return on Capital (RAROC)
        
        RAROC = (Net Income) / (Risk-Weighted Assets)
        
        Where Risk-Weighted Assets = Capital * Risk Weight
        """
        
        raroc_data = data.copy()
        
        # Calculate income (using salary as proxy for revenue)
        raroc_data['income'] = raroc_data[income_col]
        
        # Calculate costs (approximate as 40% of income if not provided)
        if cost_col:
            raroc_data['cost'] = raroc_data[cost_col]
        else:
            raroc_data['cost'] = raroc_data[income_col] * 0.40
        
        # Calculate net income
        raroc_data['net_income'] = raroc_data['income'] - raroc_data['cost']
        
        # Calculate capital (approximate as 30% of income)
        raroc_data['capital'] = raroc_data[income_col] * 0.30
        
        # Calculate risk-weighted assets
        raroc_data['risk_weighted_assets'] = raroc_data['capital'] * risk_weight
        
        # Calculate RAROC
        raroc_data['raroc'] = (raroc_data['net_income'] / raroc_data['risk_weighted_assets'].replace(0, 1)) * 100
        
        # Cap outliers
        raroc_data['raroc'] = raroc_data['raroc'].clip(-100, 500)
        
        return raroc_data
    
    @staticmethod
    def generate_raroc_waterfall(raroc_data: pd.DataFrame, 
                               group_by: str = 'country') -> dict:
        """
        Generate RAROC waterfall data showing component breakdown
        """
        
        grouping = raroc_data.groupby(group_by).agg({
            'income': 'mean',
            'cost': 'mean',
            'net_income': 'mean',
            'capital': 'mean',
            'risk_weighted_assets': 'mean',
            'raroc': 'mean'
        }).reset_index()
        
        # Get top groups
        top_groups = grouping.nlargest(5, 'raroc')
        
        waterfall_data = {
            'categories': top_groups[group_by].tolist(),
            'income': top_groups['income'].tolist(),
            'cost': (-top_groups['cost']).tolist(),
            'raroc': top_groups['raroc'].tolist()
        }
        
        return waterfall_data
    
    @staticmethod
    def dual_axis_model_trust_chart(predictions: np.ndarray, 
                                   actuals: np.ndarray) -> dict:
        """
        Create dual-axis chart showing Model Accuracy and Trust Score
        
        Model Trust = (1 - Mean Absolute Error / Mean Absolute Deviation) * 100
        """
        
        mae = np.mean(np.abs(predictions - actuals))
        mad = np.mean(np.abs(actuals - np.mean(actuals)))
        
        trust_score = (1 - mae / (mad + 1e-6)) * 100
        trust_score = max(0, min(100, trust_score))  # Clip to 0-100
        
        accuracy = 100 - (mae / np.mean(actuals) * 100) if np.mean(actuals) != 0 else 0
        accuracy = max(0, min(100, accuracy))
        
        return {
            'model_accuracy': accuracy,
            'trust_score': trust_score,
            'mae': mae,
            'mad': mad
        }
    
    @staticmethod
    def stress_test_scenarios(base_data: pd.DataFrame, 
                             metric_col: str = 'avg_salary_usd') -> dict:
        """
        Generate stress test scenarios
        - Bull Case: +15% improvement
        - Base Case: Current
        - Bear Case: -20% decline
        - Severe: -50% decline
        """
        
        base_value = base_data[metric_col].mean()
        
        scenarios = {
            'Severe Bear': base_value * 0.5,      # -50%
            'Bear Case': base_value * 0.80,       # -20%
            'Base Case': base_value,               # 0%
            'Bull Case': base_value * 1.15,       # +15%
            'Extreme Bull': base_value * 1.50     # +50%
        }
        
        scenario_details = {}
        for scenario_name, scenario_value in scenarios.items():
            impact = ((scenario_value - base_value) / base_value * 100) if base_value != 0 else 0
            probability = {
                'Severe Bear': 0.05,
                'Bear Case': 0.25,
                'Base Case': 0.40,
                'Bull Case': 0.25,
                'Extreme Bull': 0.05
            }[scenario_name]
            
            scenario_details[scenario_name] = {
                'value': scenario_value,
                'impact_percent': impact,
                'probability': probability
            }
        
        return scenario_details
    
    @staticmethod
    def stress_test_by_dimension(data: pd.DataFrame, dimension: str,
                                metric_col: str = 'avg_salary_usd') -> dict:
        """Stress test across different dimensions"""
        
        stress_results = {}
        base_avg = data[metric_col].mean()
        
        for category in data[dimension].unique():
            subset = data[data[dimension] == category]
            category_avg = subset[metric_col].mean()
            
            # Calculate stress scenarios
            stress_results[category] = {
                'base': category_avg,
                'best_case': category_avg * 1.2,
                'worst_case': category_avg * 0.8,
                'volatility': subset[metric_col].std() / category_avg if category_avg != 0 else 0,
                'sample_size': len(subset)
            }
        
        return stress_results
    
    @staticmethod
    def shap_value_mock(features: pd.DataFrame, model_prediction: np.ndarray) -> np.ndarray:
        """
        Generate mock SHAP values for feature importance
        
        Note: In production, use actual SHAP library
        This is a simplified approximation
        """
        
        shap_values = np.zeros((features.shape[0], features.shape[1]))
        
        for i, col in enumerate(features.columns):
            # Calculate correlation with target as proxy for SHAP
            if np.std(features[col]) > 0:
                corr = np.corrcoef(features[col], model_prediction)[0, 1]
                shap_values[:, i] = features[col].values * corr / np.mean(np.abs(model_prediction))
        
        return shap_values
    
    @staticmethod
    def calculate_var(returns: np.ndarray, confidence_level: float = 0.95) -> float:
        """
        Calculate Value at Risk (VaR)
        
        VaR = mean - (z_score * std_dev)
        """
        
        mean_return = np.mean(returns)
        std_return = np.std(returns)
        z_score = norm.ppf(confidence_level)
        
        var = mean_return - (z_score * std_return)
        
        return var
    
    @staticmethod
    def calculate_cvar(returns: np.ndarray, confidence_level: float = 0.95) -> float:
        """
        Calculate Conditional Value at Risk (CVaR) / Expected Shortfall
        
        Average of losses exceeding VaR
        """
        
        var = FinancialModels.calculate_var(returns, confidence_level)
        cvar = returns[returns <= var].mean()
        
        return cvar if not np.isnan(cvar) else var
    
    @staticmethod
    def rolling_projection(historical_data: pd.DataFrame,
                          metric_col: str,
                          periods: int = 6,
                          method: str = 'linear') -> pd.DataFrame:
        """
        Generate rolling 6-quarter projection
        
        Methods: 'linear', 'exponential', 'average'
        """
        
        # Prepare historical data
        hist = historical_data.copy()
        hist = hist.sort_values('posted_year')
        
        if len(hist) < 2:
            return pd.DataFrame()
        
        # Calculate trend
        years = hist['posted_year'].values
        values = hist[metric_col].values
        
        if method == 'linear':
            # Linear regression
            z = np.polyfit(years, values, 1)
            trend = z[0]
        elif method == 'exponential':
            # Exponential growth rate
            log_values = np.log(values + 1)
            z = np.polyfit(years, log_values, 1)
            trend = np.exp(z[0]) - 1
        else:  # average
            # Moving average growth
            trend = (values[-1] - values[0]) / len(values)
        
        # Project forward
        last_year = years[-1]
        last_value = values[-1]
        
        projections = []
        for i in range(1, periods + 1):
            if method == 'linear':
                proj_value = last_value + (trend * i)
            elif method == 'exponential':
                proj_value = last_value * ((1 + trend) ** i)
            else:
                proj_value = last_value + (trend * i)
            
            projections.append({
                'period': f'Q{i}',
                'year': last_year + (i / 4),
                'projected_value': proj_value
            })
        
        return pd.DataFrame(projections)
    
    @staticmethod
    def calculate_performance_metrics(data: pd.DataFrame, 
                                     actual_col: str,
                                     predicted_col: str = None) -> dict:
        """Calculate comprehensive performance metrics"""
        
        metrics = {}
        
        if predicted_col and predicted_col in data.columns:
            # Regression metrics
            actual = data[actual_col].values
            predicted = data[predicted_col].values
            
            residuals = actual - predicted
            
            metrics['mape'] = np.mean(np.abs(residuals / actual)) * 100
            metrics['rmse'] = np.sqrt(np.mean(residuals ** 2))
            metrics['mae'] = np.mean(np.abs(residuals))
            metrics['r_squared'] = 1 - (np.sum(residuals ** 2) / np.sum((actual - actual.mean()) ** 2))
        else:
            # Basic statistics
            actual = data[actual_col].values
            metrics['mean'] = np.mean(actual)
            metrics['median'] = np.median(actual)
            metrics['std'] = np.std(actual)
            metrics['cv'] = np.std(actual) / np.mean(actual) if np.mean(actual) != 0 else 0
        
        return metrics
    
    @staticmethod
    def capital_allocation_optimization(data: pd.DataFrame,
                                       dimension: str = 'country',
                                       investment_amount: float = 1000000) -> dict:
        """
        Optimize capital allocation across dimensions
        Based on ROI potential and risk
        """
        
        allocation = {}
        
        for category in data[dimension].unique():
            subset = data[data[dimension] == category]
            
            # Calculate ROI proxy
            avg_salary = subset['avg_salary_usd'].mean()
            job_count = len(subset)
            volatility = subset['avg_salary_usd'].std() / avg_salary if avg_salary != 0 else 0
            
            # ROI = (Salary * Job Count) / Risk (volatility)
            roi = (avg_salary * job_count) / (1 + volatility)
            
            allocation[category] = {
                'roi_score': roi,
                'risk_score': volatility,
                'job_count': job_count,
                'avg_salary': avg_salary
            }
        
        # Normalize allocation
        total_roi = sum([v['roi_score'] for v in allocation.values()])
        
        for category in allocation:
            allocation[category]['allocated_capital'] = \
                (allocation[category]['roi_score'] / total_roi) * investment_amount
            allocation[category]['allocation_percentage'] = \
                (allocation[category]['roi_score'] / total_roi) * 100
        
        return allocation
    
    @staticmethod
    def sensitivity_analysis(base_value: float, parameter_range: dict) -> dict:
        """
        Perform sensitivity analysis on a base value
        
        parameter_range: dict with parameter names and their ranges
        """
        
        sensitivity = {}
        
        for param_name, param_range in parameter_range.items():
            min_val, max_val = param_range
            
            sensitivity[param_name] = {
                'min_impact': ((min_val - base_value) / base_value * 100) if base_value != 0 else 0,
                'max_impact': ((max_val - base_value) / base_value * 100) if base_value != 0 else 0
            }
        
        return sensitivity
