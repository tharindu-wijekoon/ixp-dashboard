import streamlit as st
from pandas import DataFrame
from streamlit_extras.grid import grid

def render_top10_host_mcs(df: DataFrame):

    st.subheader("Top 10 Performing MCs - ICX")
    
    df_unique = df.drop_duplicates(subset=['APP ID'], keep='first')

    # -----------------------------
    # FILTERS
    # -----------------------------
    st.write("##### Filters")

    g = grid(2, vertical_align="top")   

    # Product filter
    products = sorted(df_unique["Product"].dropna().unique())
    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[],
        key="top10mcicx_product"
    )

    # Application status filter (default = approved)
    all_statuses = sorted(df_unique["Application status"].dropna().unique())
    selected_status = g.selectbox(
        "Application Status",
        options=all_statuses,
        index=all_statuses.index("approved") if "approved" in all_statuses else 0,
        key="top10mcicx_status"
    )

    # -----------------------------
    # APPLY FILTERS
    # -----------------------------
    filtered_df = df_unique.copy()

    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]

    filtered_df = filtered_df[
        filtered_df["Application status"] == selected_status
    ]

    top10 = (
        filtered_df.groupby(["Host MC", "Host Region"])["APP ID"]
        .nunique()
        .reset_index()
        .rename(columns={"APP ID": "Count"})
        .sort_values(by="Count", ascending=False)
        .head(10)
    )

    # Add Rank column
    top10.insert(0, "Rank", range(1, len(top10) + 1))

    # -----------------------------
    # SHOW TABLE
    # -----------------------------
    st.dataframe(
        top10,
        width="stretch",
        hide_index=True
    )

def render_top10_host_lcs(df: DataFrame):

    st.subheader("Top 10 Performing LCs - ICX")
    
    df_unique = df.drop_duplicates(subset=['APP ID'], keep='first')

    # -----------------------------
    # FILTERS
    # -----------------------------
    st.write("##### Filters")

    g = grid(3, vertical_align="top")   

    # Product filter
    products = sorted(df_unique["Product"].dropna().unique())
    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[],
        key="top10lcicx_product"
    )

    # Application status filter (default = approved)
    all_statuses = sorted(df_unique["Application status"].dropna().unique())
    selected_status = g.selectbox(
        "Application Status",
        options=all_statuses,
        index=all_statuses.index("approved") if "approved" in all_statuses else 0,
        key="top10lcicx_status"
    )

    regions = sorted(df_unique["Host Region"].dropna().unique())
    selected_region = g.multiselect(
        "Host Region",
        options=regions,
        default=[],
        key="top10lcicx_region"
    )

    # -----------------------------
    # APPLY FILTERS
    # -----------------------------
    filtered_df = df_unique.copy()

    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]
    
    if selected_region:
        filtered_df = filtered_df[filtered_df["Host Region"].isin(selected_region)]

    filtered_df = filtered_df[
        filtered_df["Application status"] == selected_status
    ]

    top10 = (
        filtered_df.groupby(["Host LC", "Host MC", "Host Region"])["APP ID"]
        .nunique()
        .reset_index()
        .rename(columns={"APP ID": "Count"})
        .sort_values(by="Count", ascending=False)
        .head(10)
    )

    # Add Rank column
    top10.insert(0, "Rank", range(1, len(top10) + 1))

    # -----------------------------
    # SHOW TABLE
    # -----------------------------
    st.dataframe(
        top10,
        width="stretch",
        hide_index=True
    )

def render_top10_home_mcs(df: DataFrame):

    st.subheader("Top 10 Performing MCs - OGX")
    
    df_unique = df.drop_duplicates(subset=['APP ID'], keep='first')

    # -----------------------------
    # FILTERS
    # -----------------------------
    st.write("##### Filters")

    g = grid(2, vertical_align="top")   

    # Product filter
    products = sorted(df_unique["Product"].dropna().unique())
    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[],
        key="top10mcogx_product"
    )

    # Application status filter (default = approved)
    all_statuses = sorted(df_unique["Application status"].dropna().unique())
    selected_status = g.selectbox(
        "Application Status",
        options=all_statuses,
        index=all_statuses.index("approved") if "approved" in all_statuses else 0,
        key="top10mcogx_status"
    )

    # -----------------------------
    # APPLY FILTERS
    # -----------------------------
    filtered_df = df_unique.copy()

    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]

    filtered_df = filtered_df[
        filtered_df["Application status"] == selected_status
    ]

    # -----------------------------
    # CALCULATE TOP 10 HOME MCs
    # -----------------------------
    top10 = (
        filtered_df.groupby(["Home MC", "Home Region"])["APP ID"]
        .nunique()
        .reset_index()
        .rename(columns={"APP ID": "Count"})
        .sort_values(by="Count", ascending=False)
        .head(10)
    )

    # Add Rank column
    top10.insert(0, "Rank", range(1, len(top10) + 1))

    # -----------------------------
    # SHOW TABLE
    # -----------------------------
    st.dataframe(
        top10,
        width="stretch",
        hide_index=True
    )

def render_top10_home_lcs(df: DataFrame):

    st.subheader("Top 10 Performing LCs - OGX")
    
    df_unique = df.drop_duplicates(subset=['APP ID'], keep='first')

    # -----------------------------
    # FILTERS
    # -----------------------------
    st.write("##### Filters")

    g = grid(3, vertical_align="top")   

    # Product filter
    products = sorted(df_unique["Product"].dropna().unique())
    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[],
        key="top10lcogx_product"
    )

    # Application status filter (default = approved)
    all_statuses = sorted(df_unique["Application status"].dropna().unique())
    selected_status = g.selectbox(
        "Application Status",
        options=all_statuses,
        index=all_statuses.index("approved") if "approved" in all_statuses else 0,
        key="top10lcogx_status"
    )

    regions = sorted(df_unique["Home Region"].dropna().unique())
    selected_region = g.multiselect(
        "Home Region",
        options=regions,
        default=[],
        key="top10lcogx_region"
    )

    # -----------------------------
    # APPLY FILTERS
    # -----------------------------
    filtered_df = df_unique.copy()

    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]
    
    if selected_region:
        filtered_df = filtered_df[filtered_df["Home Region"].isin(selected_region)]

    filtered_df = filtered_df[
        filtered_df["Application status"] == selected_status
    ]

    top10 = (
        filtered_df.groupby(["Home LC", "Home MC", "Home Region"])["APP ID"]
        .nunique()
        .reset_index()
        .rename(columns={"APP ID": "Count"})
        .sort_values(by="Count", ascending=False)
        .head(10)
    )

    # Add Rank column
    top10.insert(0, "Rank", range(1, len(top10) + 1))

    # -----------------------------
    # SHOW TABLE
    # -----------------------------
    st.dataframe(
        top10,
        width="stretch",
        hide_index=True
    )