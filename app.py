import streamlit as st
import pandas as pd

from dashboards import status_overview

st.set_page_config(page_title="IXP Dashboard", layout="wide")
st.title("IXP Dashboard")

# Load data
df = pd.read_csv('./data/IXP-data.csv')

# STATUS OVERVIEW DASHBOARD
status_overview.render_status_overview_dashboard(df)
