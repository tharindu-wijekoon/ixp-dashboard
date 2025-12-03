import streamlit as st
import pandas as pd
from streamlit_extras.grid import grid
import plotly.express as px

def render_position_status_dashboard(df):
    st.title("Position Status Dashboard")

    priority_order = {
        "Active Role": 1,
        "Inactive Role": 2,
        "Terminated": 3,
        "other": 4
    }

    # Map statuses to their priority values
    df["priority"] = df["Position Status"].map(priority_order).fillna(priority_order["other"])

    # Select the application with the highest priority for each APP ID
    best_status_df = df.loc[df.groupby("APP ID")["priority"].idxmin()]

    st.write("##### Filters")

    products = sorted(best_status_df["Product"].dropna().unique())
    home_regions = sorted(best_status_df["Home Region"].dropna().unique())
    host_regions = sorted(best_status_df["Host Region"].dropna().unique())

    g = grid(3, vertical_align="top")

    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[]
    )

    selected_home_region = g.multiselect(
        "Home Region",
        options=home_regions,
        default=[]
    )

    selected_host_region = g.multiselect(
        "Host Region",
        options=host_regions,
        default=[]
    )

    # Apply filters
    filtered_df = best_status_df.copy()
    
    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]
    
    if selected_home_region:
        filtered_df = filtered_df[filtered_df["Home Region"].isin(selected_home_region)]
    
    if selected_host_region:
        filtered_df = filtered_df[filtered_df["Host Region"].isin(selected_host_region)]

    status_counts = filtered_df["Position Status"].value_counts().reset_index()
    status_counts.columns = ["Position Status", "Count"]

    fig = px.pie(
        status_counts,
        names="Position Status",
        values="Count",
        color="Position Status",
        hole=0.45
    )

    st.plotly_chart(fig, width="stretch")

    # ---------------------------
    # SHOW RAW TABLE (OPTIONAL)
    # ---------------------------
    # st.write("### Best Position Status per APP ID")
    # st.dataframe(best_status_df, use_container_width=True)

