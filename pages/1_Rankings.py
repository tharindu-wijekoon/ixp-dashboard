import streamlit as st
import pandas as pd
from dashboards import ranking

df = pd.read_csv('./data/IXP-data.csv')

st.title("Rankings Dashboard")

ranking.render_top10_host_mcs(df)
ranking.render_top10_host_lcs(df)
ranking.render_top10_home_mcs(df)
ranking.render_top10_home_lcs(df)