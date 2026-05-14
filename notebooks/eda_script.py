import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

# Set plotting style
sns.set_theme(style="whitegrid")

def run_eda():
    print("Starting EDA...")
    os.makedirs('data/outputs', exist_ok=True)
    
    # 1. Load Material Data
    mat_df = pd.read_csv('data/raw/DS1_material_properties_5500.csv')
    
    # Material EDA
    print("\n--- Material Properties ---")
    print(mat_df.info())
    print(mat_df.describe())
    
    # Plot 1: Correlation Heatmap for Material Properties
    plt.figure(figsize=(10, 8))
    # Select only numeric columns
    num_cols = mat_df.select_dtypes(include=[np.number]).columns
    if len(num_cols) > 1:
        sns.heatmap(mat_df[num_cols].corr(), annot=True, cmap='coolwarm', fmt=".2f")
        plt.title("Correlation Matrix: Material Properties")
        plt.tight_layout()
        plt.savefig('data/outputs/material_correlation.png')
        print("Saved material_correlation.png")
    
    # 2. Load Commodity Data
    com_df = pd.read_csv('data/raw/DS2_commodity_prices_10yr.csv')
    
    print("\n--- Commodity Prices ---")
    print(com_df.info())
    print(com_df.describe())
    
    # Identify a date column
    date_col = next((col for col in com_df.columns if 'date' in col.lower() or 'time' in col.lower()), None)
    
    # Plot 2: Commodity Prices Over Time
    if date_col and len(com_df.columns) > 1:
        com_df[date_col] = pd.to_datetime(com_df[date_col])
        com_df = com_df.sort_values(by=date_col)
        
        # Pick the first numeric column other than date to plot
        num_cols_com = [c for c in com_df.select_dtypes(include=[np.number]).columns if c != date_col]
        if num_cols_com:
            target_col = num_cols_com[0]
            fig = px.line(com_df, x=date_col, y=target_col, title=f'{target_col} Over Time')
            fig.write_html('data/outputs/commodity_timeseries.html')
            print("Saved commodity_timeseries.html")
            
    # 3. Load Infrastructure Bridges
    inf_df = pd.read_csv('data/raw/DS3_infrastructure_bridges_5000.csv')
    print("\n--- Infrastructure Bridges ---")
    print(inf_df.info())
    
    # Plot 3: Condition Distribution
    cond_col = next((col for col in inf_df.columns if 'condition' in col.lower()), None)
    if cond_col:
        plt.figure(figsize=(8, 5))
        sns.countplot(data=inf_df, x=cond_col, palette='viridis')
        plt.title('Bridge Condition Distribution')
        plt.tight_layout()
        plt.savefig('data/outputs/bridge_condition_dist.png')
        print("Saved bridge_condition_dist.png")

    print("\nEDA completed. Outputs saved in data/outputs/")

if __name__ == "__main__":
    run_eda()
