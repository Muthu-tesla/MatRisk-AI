import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import joblib
import os

st.set_page_config(page_title="MatRisk AI", layout="wide")

# Sidebar
st.sidebar.title("MatRisk AI")
st.sidebar.markdown("Predictive Material Intelligence for Financial Risk Modelling")
page = st.sidebar.radio("Navigation", ["Overview", "Material Analysis", "Infrastructure Risk", "MatRisk Lab (Sim)"])

@st.cache_data
def load_data():
    # Load basic sample for dashboard
    try:
        mat_df = pd.read_csv('data/raw/DS1_material_properties_5500.csv')
        inf_df = pd.read_csv('data/raw/DS3_infrastructure_bridges_5000.csv')
        return mat_df, inf_df
    except Exception as e:
        st.error(f"Error loading datasets: {e}")
        return pd.DataFrame(), pd.DataFrame()

mat_df, inf_df = load_data()

if page == "Overview":
    st.title("MatRisk AI Dashboard")
    st.markdown("""
    Welcome to the **MatRisk AI** platform.
    This system bridges Material Science, Financial Analytics, and Infrastructure Failure Prediction.
    
    Use the sidebar to navigate between domains.
    """)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Material Records", len(mat_df))
    with col2:
        st.metric("Infrastructure Assets", len(inf_df))

elif page == "Material Analysis":
    st.title("Material Property Intelligence")
    if not mat_df.empty:
        st.dataframe(mat_df.head(10))
        
        num_cols = mat_df.select_dtypes(include=np.number).columns.tolist()
        if len(num_cols) >= 2:
            x_axis = st.selectbox("X-axis", num_cols, index=0)
            y_axis = st.selectbox("Y-axis", num_cols, index=1)
            
            fig = px.scatter(mat_df, x=x_axis, y=y_axis, title=f"{y_axis} vs {x_axis}", color_discrete_sequence=['#00D2D3'])
            st.plotly_chart(fig, use_container_width=True)

elif page == "Infrastructure Risk":
    st.title("Infrastructure Asset Analytics")
    if not inf_df.empty:
        st.dataframe(inf_df.head(10))
        
        # Plot condition if exists
        cond_col = next((col for col in inf_df.columns if 'condition' in col.lower()), None)
        if cond_col:
            fig = px.histogram(inf_df, x=cond_col, title="Bridge Condition Distribution", color=cond_col)
            st.plotly_chart(fig, use_container_width=True)

elif page == "MatRisk Lab (Sim)":
    st.title("MatRisk Lab: Gamified Simulation")
    st.markdown("### Manage your Infrastructure Portfolio against Commodity Shocks")
    
    st.info("Simulation Engine is currently initializing...")
    
    budget = st.slider("Select Investment Budget ($M)", 10, 500, 100)
    risk_appetite = st.select_slider("Risk Appetite", options=["Low", "Medium", "High"])
    
    if st.button("Run Simulation"):
        st.success(f"Simulation started with ${budget}M and {risk_appetite} risk.")
        # Placeholders for future logic
        st.line_chart(np.random.randn(20, 3) * budget/10, height=300)
