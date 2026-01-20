"""
Visualization Charts Module
All chart types for the dashboard including Pareto, Scatter, Prediction, Dual-Axis, etc.
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st


class ChartsGenerator:
    """Generate all types of visualizations"""
    
    # Color palette
    COLORS = {
        'primary': '#1f77b4',
        'secondary': '#ff7f0e',
        'success': '#2ca02c',
        'danger': '#d62728',
        'warning': '#ff9800',
        'info': '#17a2b8',
        'light': '#e9ecef',
        'dark': '#343a40'
    }
    
    @staticmethod
    def pareto_chart(data: pd.DataFrame, category_col: str, value_col: str, 
                     title: str = "Pareto Chart") -> go.Figure:
        """
        Create Pareto chart (80/20 rule visualization)
        Shows cumulative percentage on secondary axis
        """
        df = data.groupby(category_col)[value_col].sum().sort_values(ascending=False).head(20)
        
        cumsum = df.cumsum()
        cumsum_pct = (cumsum / cumsum.iloc[-1] * 100)
        
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        # Add bar chart
        fig.add_trace(
            go.Bar(
                x=df.index,
                y=df.values,
                name=value_col,
                marker_color=ChartsGenerator.COLORS['primary'],
                opacity=0.7
            ),
            secondary_y=False
        )
        
        # Add cumulative line
        fig.add_trace(
            go.Scatter(
                x=cumsum_pct.index,
                y=cumsum_pct.values,
                name="Cumulative %",
                mode='lines+markers',
                marker_color=ChartsGenerator.COLORS['danger'],
                line=dict(width=3)
            ),
            secondary_y=True
        )
        
        # Add 80% reference line
        fig.add_hline(y=80, secondary_y=True, line_dash="dash", 
                      line_color="gray", annotation_text="80% Target")
        
        fig.update_yaxes(title_text=value_col, secondary_y=False)
        fig.update_yaxes(title_text="Cumulative %", secondary_y=True)
        fig.update_xaxes(title_text=category_col)
        fig.update_layout(
            title=title,
            hovermode='x unified',
            height=500,
            template='plotly_white'
        )
        
        return fig
    
    @staticmethod
    def scatter_plot(data: pd.DataFrame, x_col: str, y_col: str, 
                    color_col: str = None, size_col: str = None,
                    title: str = "Scatter Plot") -> go.Figure:
        """Create scatter plot with optional color and size dimensions"""
        
        fig = px.scatter(
            data,
            x=x_col,
            y=y_col,
            color=color_col,
            size=size_col,
            hover_data=[x_col, y_col, color_col, size_col],
            title=title,
            color_continuous_scale='Viridis'
        )
        
        fig.update_layout(
            height=500,
            template='plotly_white',
            hovermode='closest'
        )
        
        return fig
    
    @staticmethod
    def historical_prediction_chart(historical_data: pd.DataFrame, 
                                    prediction_data: pd.DataFrame,
                                    x_col: str, y_col: str,
                                    title: str = "Historical Data with Predictions") -> go.Figure:
        """Create chart showing historical data and future predictions"""
        
        fig = make_subplots(specs=[[{"secondary_y": False}]])
        
        # Historical data
        fig.add_trace(
            go.Scatter(
                x=historical_data[x_col],
                y=historical_data[y_col],
                mode='lines+markers',
                name='Historical',
                line=dict(color=ChartsGenerator.COLORS['primary'], width=3),
                marker=dict(size=8)
            )
        )
        
        # Prediction data
        fig.add_trace(
            go.Scatter(
                x=prediction_data[x_col],
                y=prediction_data[y_col],
                mode='lines+markers',
                name='Forecast',
                line=dict(color=ChartsGenerator.COLORS['warning'], width=3, dash='dash'),
                marker=dict(size=8)
            )
        )
        
        # Confidence interval
        if 'upper_bound' in prediction_data.columns and 'lower_bound' in prediction_data.columns:
            fig.add_trace(
                go.Scatter(
                    x=prediction_data[x_col].tolist() + prediction_data[x_col].tolist()[::-1],
                    y=prediction_data['upper_bound'].tolist() + prediction_data['lower_bound'].tolist()[::-1],
                    fill='toself',
                    fillcolor='rgba(255, 152, 0, 0.2)',
                    line=dict(color='rgba(255, 152, 0, 0)'),
                    name='Confidence Interval'
                )
            )
        
        fig.update_layout(
            title=title,
            xaxis_title=x_col,
            yaxis_title=y_col,
            height=500,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    @staticmethod
    def dual_axis_chart(data: pd.DataFrame, x_col: str, y1_col: str, y2_col: str,
                       y1_name: str = None, y2_name: str = None,
                       title: str = "Dual Axis Chart") -> go.Figure:
        """Create dual-axis chart"""
        
        y1_name = y1_name or y1_col
        y2_name = y2_name or y2_col
        
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        fig.add_trace(
            go.Bar(
                x=data[x_col],
                y=data[y1_col],
                name=y1_name,
                marker_color=ChartsGenerator.COLORS['primary'],
                opacity=0.7
            ),
            secondary_y=False
        )
        
        fig.add_trace(
            go.Scatter(
                x=data[x_col],
                y=data[y2_col],
                name=y2_name,
                mode='lines+markers',
                line=dict(color=ChartsGenerator.COLORS['danger'], width=3),
                marker=dict(size=10)
            ),
            secondary_y=True
        )
        
        fig.update_yaxes(title_text=y1_name, secondary_y=False)
        fig.update_yaxes(title_text=y2_name, secondary_y=True)
        fig.update_layout(
            title=title,
            height=500,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    @staticmethod
    def outlier_plot(data: pd.DataFrame, x_col: str, y_col: str, 
                    outliers: pd.DataFrame = None,
                    title: str = "Outlier Detection") -> go.Figure:
        """Create scatter plot highlighting outliers"""
        
        # Normal points
        fig = go.Figure()
        
        if outliers is not None and len(outliers) > 0:
            normal = data[~data.index.isin(outliers.index)]
            
            fig.add_trace(
                go.Scatter(
                    x=normal[x_col],
                    y=normal[y_col],
                    mode='markers',
                    name='Normal',
                    marker=dict(size=8, color=ChartsGenerator.COLORS['info']),
                    text=[f"{x_col}: {x}<br>{y_col}: {y}" for x, y in zip(normal[x_col], normal[y_col])],
                    hovertemplate='%{text}<extra></extra>'
                )
            )
            
            fig.add_trace(
                go.Scatter(
                    x=outliers[x_col],
                    y=outliers[y_col],
                    mode='markers',
                    name='Outliers',
                    marker=dict(size=12, color=ChartsGenerator.COLORS['danger'], 
                               symbol='star', line=dict(width=2)),
                    text=[f"{x_col}: {x}<br>{y_col}: {y}" for x, y in zip(outliers[x_col], outliers[y_col])],
                    hovertemplate='%{text}<extra></extra>'
                )
            )
        else:
            fig.add_trace(
                go.Scatter(
                    x=data[x_col],
                    y=data[y_col],
                    mode='markers',
                    marker=dict(size=8, color=ChartsGenerator.COLORS['info'])
                )
            )
        
        fig.update_layout(
            title=title,
            xaxis_title=x_col,
            yaxis_title=y_col,
            height=500,
            template='plotly_white'
        )
        
        return fig
    
    @staticmethod
    def comparison_matrix_heatmap(data: pd.DataFrame, title: str = "Comparison Matrix") -> go.Figure:
        """Create heatmap for comparison matrix"""
        
        fig = go.Figure(data=go.Heatmap(
            z=data.values,
            x=data.columns,
            y=data.index,
            colorscale='RdYlGn',
            text=data.values,
            texttemplate='%{text:.2f}',
            textfont={"size": 10}
        ))
        
        fig.update_layout(
            title=title,
            height=500,
            template='plotly_white'
        )
        
        return fig
    
    @staticmethod
    def growth_trends_chart(data: pd.DataFrame, x_col: str, value_cols: list,
                           title: str = "Growth Trends") -> go.Figure:
        """Create multi-line growth trends chart"""
        
        fig = go.Figure()
        
        colors = [ChartsGenerator.COLORS['primary'], ChartsGenerator.COLORS['secondary'],
                 ChartsGenerator.COLORS['success'], ChartsGenerator.COLORS['danger']]
        
        for i, col in enumerate(value_cols):
            fig.add_trace(
                go.Scatter(
                    x=data[x_col],
                    y=data[col],
                    mode='lines+markers',
                    name=col,
                    line=dict(width=2, color=colors[i % len(colors)]),
                    marker=dict(size=8)
                )
            )
        
        fig.update_layout(
            title=title,
            xaxis_title=x_col,
            yaxis_title='Value',
            height=500,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    @staticmethod
    def cumulative_performance_tracker(data: pd.DataFrame, x_col: str, y_col: str,
                                      title: str = "Cumulative Performance Tracker") -> go.Figure:
        """Create cumulative performance chart with growth rate"""
        
        sorted_data = data.sort_values(x_col)
        sorted_data['cumulative'] = sorted_data[y_col].cumsum()
        
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        # Cumulative bar
        fig.add_trace(
            go.Bar(
                x=sorted_data[x_col],
                y=sorted_data[y_col],
                name='Periodic Value',
                marker_color=ChartsGenerator.COLORS['primary'],
                opacity=0.7
            ),
            secondary_y=False
        )
        
        # Cumulative line
        fig.add_trace(
            go.Scatter(
                x=sorted_data[x_col],
                y=sorted_data['cumulative'],
                name='Cumulative',
                mode='lines+markers',
                line=dict(color=ChartsGenerator.COLORS['success'], width=3),
                marker=dict(size=8)
            ),
            secondary_y=True
        )
        
        fig.update_yaxes(title_text="Periodic Value", secondary_y=False)
        fig.update_yaxes(title_text="Cumulative Value", secondary_y=True)
        fig.update_layout(
            title=title,
            height=500,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    @staticmethod
    def seasonality_heatmap(data: pd.DataFrame, period_col: str, value_col: str,
                           category_col: str = None,
                           title: str = "Seasonality Heatmap") -> go.Figure:
        """Create seasonality heatmap"""
        
        if category_col:
            pivot_data = data.pivot_table(values=value_col, index=category_col, 
                                         columns=period_col, aggfunc='mean')
        else:
            pivot_data = data.groupby(period_col)[value_col].mean().to_frame().T
        
        fig = go.Figure(data=go.Heatmap(
            z=pivot_data.values,
            x=pivot_data.columns,
            y=pivot_data.index,
            colorscale='YlOrRd',
            text=pivot_data.values,
            texttemplate='%{text:.2f}',
            textfont={"size": 9}
        ))
        
        fig.update_layout(
            title=title,
            height=500,
            template='plotly_white'
        )
        
        return fig
    
    @staticmethod
    def roc_curve(y_true: np.ndarray, y_score: np.ndarray,
                 title: str = "ROC Curve") -> go.Figure:
        """Create ROC curve for model evaluation"""
        from sklearn.metrics import roc_curve, auc
        
        fpr, tpr, _ = roc_curve(y_true, y_score)
        roc_auc = auc(fpr, tpr)
        
        fig = go.Figure()
        
        # ROC curve
        fig.add_trace(
            go.Scatter(
                x=fpr,
                y=tpr,
                mode='lines',
                name=f'ROC Curve (AUC = {roc_auc:.3f})',
                line=dict(color=ChartsGenerator.COLORS['primary'], width=3),
                fill='tozeroy',
                fillcolor='rgba(31, 119, 180, 0.2)'
            )
        )
        
        # Random classifier line
        fig.add_trace(
            go.Scatter(
                x=[0, 1],
                y=[0, 1],
                mode='lines',
                name='Random Classifier',
                line=dict(color='gray', width=2, dash='dash')
            )
        )
        
        fig.update_layout(
            title=title,
            xaxis_title='False Positive Rate',
            yaxis_title='True Positive Rate',
            height=500,
            template='plotly_white'
        )
        
        return fig
    
    @staticmethod
    def performance_matrix_table(data: pd.DataFrame, title: str = "Performance Matrix") -> go.Figure:
        """Create performance matrix as table"""
        
        fig = go.Figure(data=[go.Table(
            header=dict(
                values=['<b>' + str(x) + '</b>' for x in data.columns],
                fill_color=ChartsGenerator.COLORS['primary'],
                align='center',
                font=dict(color='white', size=12)
            ),
            cells=dict(
                values=[data[col] for col in data.columns],
                fill_color='lavender',
                align='center',
                font=dict(size=11),
                height=30
            )
        )])
        
        fig.update_layout(
            title=title,
            height=500,
            margin=dict(l=0, r=0, t=40, b=0)
        )
        
        return fig
    
    @staticmethod
    def stress_test_slider_chart(scenarios: dict, title: str = "Stress Test Scenarios") -> go.Figure:
        """Create stress test scenario visualization"""
        
        categories = list(scenarios.keys())
        fig = go.Figure()
        
        # Add traces for each scenario
        for scenario_name, values in scenarios.items():
            fig.add_trace(
                go.Bar(
                    name=scenario_name,
                    x=categories,
                    y=values,
                    opacity=0.8
                )
            )
        
        fig.update_layout(
            title=title,
            barmode='group',
            height=500,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    @staticmethod
    def shap_value_heatmap(feature_names: list, sample_values: list, shap_values: list,
                          title: str = "SHAP Value Impact Heatmap") -> go.Figure:
        """Create SHAP value impact heatmap"""
        
        fig = go.Figure(data=go.Heatmap(
            z=shap_values,
            x=feature_names,
            y=[f'Sample {i+1}' for i in range(len(sample_values))],
            colorscale='RdBu_r',
            text=shap_values,
            texttemplate='%{text:.3f}',
            textfont={"size": 8}
        ))
        
        fig.update_layout(
            title=title,
            height=500,
            template='plotly_white'
        )
        
        return fig
    
    @staticmethod
    def rolling_projection_chart(historical: pd.DataFrame, projections: pd.DataFrame,
                                x_col: str, y_col: str,
                                title: str = "Rolling 6-Quarter Projection") -> go.Figure:
        """Create rolling projection chart"""
        
        fig = go.Figure()
        
        # Historical data
        fig.add_trace(
            go.Scatter(
                x=historical[x_col],
                y=historical[y_col],
                mode='lines+markers',
                name='Historical',
                line=dict(color=ChartsGenerator.COLORS['primary'], width=3),
                marker=dict(size=8)
            )
        )
        
        # Projected data
        fig.add_trace(
            go.Scatter(
                x=projections[x_col],
                y=projections[y_col],
                mode='lines+markers',
                name='Projected',
                line=dict(color=ChartsGenerator.COLORS['warning'], width=3, dash='dash'),
                marker=dict(size=8)
            )
        )
        
        fig.update_layout(
            title=title,
            xaxis_title='Quarter',
            yaxis_title=y_col,
            height=500,
            template='plotly_white',
            hovermode='x unified'
        )
        
        return fig
    
    @staticmethod
    def waterfall_chart(categories: list, values: list, title: str = "Waterfall Chart") -> go.Figure:
        """Create waterfall chart for RAROC analysis"""
        
        fig = go.Figure(go.Waterfall(
            name="RAROC",
            orientation="v",
            x=categories,
            y=values,
            connector={"line": {"color": "rgba(63, 63, 63, 0.5)"}},
            increasing={"marker": {"color": ChartsGenerator.COLORS['success']}},
            decreasing={"marker": {"color": ChartsGenerator.COLORS['danger']}},
            totals={"marker": {"color": ChartsGenerator.COLORS['primary']}}
        ))
        
        fig.update_layout(
            title=title,
            height=500,
            template='plotly_white'
        )
        
        return fig
