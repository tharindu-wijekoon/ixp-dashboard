import streamlit as st
import pandas as pd
from dashboards import position_status, position_counts

df = pd.read_csv('./data/IXP-data.csv')

st.title("Position Status & Role Dashboards")

position_status.render_position_status_dashboard(df)
position_counts.render_function_dashboard(df)
position_counts.render_role_dashboard(df)
