import streamlit as st
from utils.data_loader import load_data
from components.overview import render_overview
from components.fem_by_decade import render_fem_by_decade
from components.hypothesis_self_sacrificing import render_hypothesis_self_sacrificing
from components.hair_color_chart import hair_color_chart
from components.power_type_distr import power_type_distr
from components.school_year_distr import school_year_distr

st.set_page_config(page_title="Girl-Centered Action Media", layout="wide")
st.title("Girl-Centered Action Media")

df = load_data()

render_overview(df)
render_fem_by_decade(df)
render_hypothesis_self_sacrificing(df)
hair_color_chart(df)
power_type_distr(df)
school_year_distr(df)

decades = st.sidebar.multiselect(
    "Select Decade",
    options=df["decade"].unique(),
    default=df["decade"].unique()
)

filtered_df = df[df["decade"].isin(decades)]
