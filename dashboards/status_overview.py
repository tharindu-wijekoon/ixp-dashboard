import streamlit as st
from streamlit_extras.grid import grid
import plotly.express as px
import pandas as pd

STATUS_ORDER = ['open', 'accepted', 'approved', 'realized', 'finished', 'complete']

STATUS_DISPLAY = {
    "open": "Open",
    "accepted": "Accepted",
    "approved": "Approved",
    "realized": "Realized",
    "finished": "Finished",
    "complete": "Complete"
}

def render_status_overview_dashboard(df: pd.DataFrame):
    # Deduplicate based on APP ID
    df_unique = df.drop_duplicates(subset=['APP ID'], keep='first')

    # ----------------------------
    # KPI SECTION
    # ----------------------------
    st.subheader("Application Status Overview")

    # ----------------------------
    # FILTERS (below the subheader)
    # ----------------------------

    st.write("##### Filters")

    # Create a grid with 2 columns per row (auto-wrap)
    g = grid(5, vertical_align="top")    

    # GRID FILTERS
    products = df_unique["Product"].unique().tolist()
    selected_product = g.multiselect(
        "Product",
        options=products,
        default=[]
    )

    home_regions = df_unique["Home Region"].unique().tolist()
    selected_home_region = g.multiselect(
        "Home Region",
        options=home_regions,
        default=[]
    )

    host_regions = df_unique["Host Region"].unique().tolist()
    selected_host_region = g.multiselect(
        "Host Region",
        options=host_regions,
        default=[]
    )

    home_mcs = df_unique["Home MC"].unique().tolist()
    selected_home_mc = g.multiselect(
        "Home MC",
        options=home_mcs,
        default=[]
    )

    host_mcs = df_unique["Host MC"].unique().tolist()
    selected_host_mc = g.multiselect(
        "Host MC",
        options=host_mcs,
        default=[]
    )


    # ----------------------------
    # APPLY ALL FILTERS
    # ----------------------------
    filtered_df = df_unique.copy()

    # Apply each filter only if selections are made
    if selected_product:
        filtered_df = filtered_df[filtered_df["Product"].isin(selected_product)]

    if selected_home_region:
        filtered_df = filtered_df[filtered_df["Home Region"].isin(selected_home_region)]

    if selected_host_region:
        filtered_df = filtered_df[filtered_df["Host Region"].isin(selected_host_region)]

    if selected_home_mc:
        filtered_df = filtered_df[filtered_df["Home MC"].isin(selected_home_mc)]

    if selected_host_mc:
        filtered_df = filtered_df[filtered_df["Host MC"].isin(selected_host_mc)]

    # ----------------------------
    # KPI TILES
    # ----------------------------
    cols = st.columns(len(STATUS_ORDER))

    for i, status in enumerate(STATUS_ORDER):
        count = filtered_df[filtered_df["Application status"] == status]["APP ID"].nunique()

        with cols[i]:
            st.markdown(
                f"""
                <div style="
                    padding: 20px;
                    border-radius: 12px;
                    background-color: #f5f5f5;
                    text-align: center;
                    box-shadow: 0 2px 6px rgba(0,0,0,0.2);
                ">
                    <div style="font-size: 20px; font-weight: 600; color: #444;">
                        {STATUS_DISPLAY[status]}
                    </div>
                    <div style="font-size: 34px; font-weight: 700; margin-top: 8px; color: #1A73E8;">
                        {count}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # ----------------------------
    # FUNNEL CHART (Cone Style)
    # ----------------------------
    st.subheader("Application Funnel")

    # Reverse order so that OPEN → COMPLETE flows top → bottom
    reversed_status = list(STATUS_ORDER)

    funnel_counts = [
        filtered_df[filtered_df["Application status"] == status]["APP ID"].nunique()
        for status in reversed_status
    ]

    funnel_df = pd.DataFrame({
        "Status": [STATUS_DISPLAY[s] for s in reversed_status],
        "Count": funnel_counts
    })

    fig = px.funnel_area(
        funnel_df,
        names="Status",
        values="Count",
        color="Status",
    )

    fig.update_layout(
        height=600,
        legend_title="Status",
    )

    st.plotly_chart(fig, width="stretch")
