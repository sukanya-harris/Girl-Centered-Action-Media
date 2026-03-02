import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

def power_type_distr(df):
    st.header('Power Type Distribution')
    st.write("Are heroines more often elemental, emotional, or technological based?")

    power_counts = df["power_type"].value_counts()

    fig = go.Figure(data=[go.Pie(
        labels=power_counts.index,
        values=power_counts.values,
        hole = 0.3)]
    )

    st.plotly_chart(fig)