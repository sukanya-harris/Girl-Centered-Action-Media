import streamlit as st
from components.outfit_by_decade import outfit_color_heatmap

def render_overview(df):
    st.header("Overview")

    col1, col2, col3, col4 = st.columns(4)

    total_characters = len(df)
    leaders_percent = df["leader"].mean() * 100 if "leader" in df.columns else 0
    fem_coded_percent = df["traditionally_fem_coded"].mean() * 100 if "traditionally_fem_coded" in df.columns else 0
    emotion_driven_percent = df["emotion_driven"].mean() * 100 if "emotion_driven" in df.columns else 0

    col1.metric("Total Characters", total_characters)
    col2.metric("Leaders %", f"{leaders_percent:.1f}%")
    col3.metric("Fem Coded %", f"{fem_coded_percent:.1f}%")
    col4.metric("Emotion Driven %", f"{emotion_driven_percent:.1f}%")

    st.subheader("Outfit Colors by Decade")
    st.write("How have magical girl outfit colors evolved over time?")
    st.plotly_chart(outfit_color_heatmap(df))