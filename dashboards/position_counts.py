import streamlit as st
from streamlit_extras.grid import grid
from pandas import DataFrame
import plotly.express as px

def render_function_dashboard(df: DataFrame):
    st.subheader("Per Function Distribution")

    st.write("##### Filters")

    products = sorted(df["Product"].dropna().unique())
    home_regions = sorted(df["Home Region"].dropna().unique())
    host_regions = sorted(df["Host Region"].dropna().unique())
    term = sorted(df["Term"].dropna().unique())
    role = sorted(df["Role"].dropna().unique())
    duration = sorted(df["Duration"].dropna().unique())

    g = grid(6, vertical_align="top")

    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[],
        key="positionc_product_filter"
    )

    selected_home_region = g.multiselect(
        "Home Region",
        options=home_regions,
        default=[],
        key="positionc_home_region_filter"
    )

    selected_host_region = g.multiselect(
        "Host Region",
        options=host_regions,
        default=[],
        key="positionc_host_region_filter"
    )

    selected_term = g.multiselect(
        "Term",
        options=term,
        default=[],
        key="positionc_term_filter"
    )

    selected_role = g.multiselect(
        "Role",
        options=role,
        default=[],
        key="positionc_role_filter"
    )

    selected_duration = g.multiselect(
        "Duration",
        options=duration,
        default=[],
        key="positionc_duration_filter"
    )

    # Apply filters
    filtered_df = df.copy()
    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]
    if selected_home_region:
        filtered_df = filtered_df[filtered_df["Home Region"].isin(selected_home_region)]
    if selected_host_region:
        filtered_df = filtered_df[filtered_df["Host Region"].isin(selected_host_region)]
    if selected_term:
        filtered_df = filtered_df[filtered_df["Term"].isin(selected_term)]
    if selected_role:
        filtered_df = filtered_df[filtered_df["Role"].isin(selected_role)]
    if selected_duration:
        filtered_df = filtered_df[filtered_df["Duration"].isin(selected_duration)]

    function_counts = (
        filtered_df.groupby("Function")["APP ID"]
        .nunique()
        .reset_index()
        .sort_values(by="APP ID", ascending=False)
    )

    fig = px.bar(
        function_counts,
        y="Function",
        x="APP ID",
        orientation="h",
        text="APP ID",
    )

    fig.update_layout(
        xaxis_title="Unique APP IDs",
        yaxis_title="Function",
        height=600,
        showlegend=False
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, width="stretch")

def render_role_dashboard(df: DataFrame):
    st.subheader("Per Role Distribution")

    st.write("##### Filters")

    products = sorted(df["Product"].dropna().unique())
    home_regions = sorted(df["Home Region"].dropna().unique())
    host_regions = sorted(df["Host Region"].dropna().unique())
    term = sorted(df["Term"].dropna().unique())
    function = sorted(df["Function"].dropna().unique())
    duration = sorted(df["Duration"].dropna().unique())

    g = grid(6, vertical_align="top")
    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[],
        key="positionr_product_filter"
    )
    selected_home_region = g.multiselect(
        "Home Region",
        options=home_regions,
        default=[],
        key="positionr_home_region_filter"
    )
    selected_host_region = g.multiselect(
        "Host Region",
        options=host_regions,
        default=[],
        key="positionr_host_region_filter"
    )
    selected_term = g.multiselect(
        "Term",
        options=term,
        default=[],
        key="positionr_term_filter"
    )
    selected_function = g.multiselect(
        "Function",
        options=function,
        default=[],
        key="positionr_function_filter"
    )
    selected_duration = g.multiselect(
        "Duration",
        options=duration,
        default=[],
        key="positionr_duration_filter"
    )
    
    # Apply filters
    filtered_df = df.copy()
    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]
    if selected_home_region:
        filtered_df = filtered_df[filtered_df["Home Region"].isin(selected_home_region)]
    if selected_host_region:
        filtered_df = filtered_df[filtered_df["Host Region"].isin(selected_host_region)]
    if selected_term:
        filtered_df = filtered_df[filtered_df["Term"].isin(selected_term)]
    if selected_function:
        filtered_df = filtered_df[filtered_df["Function"].isin(selected_function)]
    if selected_duration:
        filtered_df = filtered_df[filtered_df["Duration"].isin(selected_duration)]
    
    role_counts = (
        filtered_df.groupby("Role")["APP ID"]
        .nunique()
        .reset_index()
        .sort_values(by="APP ID", ascending=False)
    )

    fig = px.bar(
        role_counts,
        y="Role",
        x="APP ID",
        orientation="h",
        text="APP ID",
    )

    fig.update_layout(
        xaxis_title="Unique APP IDs",
        yaxis_title="Role",
        height=600,
        showlegend=False
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, width="stretch")
