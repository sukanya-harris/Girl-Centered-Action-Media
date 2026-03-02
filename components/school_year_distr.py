import streamlit as st
import plotly.express as px

def school_year_distr(df):
    st.header('School Year Distribution')
    st.write("Are magical/girl-power stories centered on early adolescence?")

    year_counts = df["school_year"].value_counts()

    fig = px.bar(
        x = year_counts.index,
        y = year_counts.values,
        labels={'x': 'School Year', 'y': 'Count'},
        title = "Distribution of Heroines by School Year"
    )

    st.plotly_chart(fig)