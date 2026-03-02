import streamlit as st
import plotly.express as px

def hair_color_chart(df):
    st.header('Hair Color Distribution')

    color_counts = df["hair_color"].value_counts()

    fig = px.bar(
        x = color_counts.index,
        y = color_counts.values,
        labels={'x': 'Hair Color', 'y': 'Count'},
        title = "Most Common Hair Colors Among Heroines"
    )

    st.plotly_chart(fig)