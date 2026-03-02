import streamlit as st
import plotly.express as px

def render_fem_by_decade(df):
    st.header('Traditionally Fem Coded Characters by Decade')

    fem_by_decade = df.groupby('decade')['traditionally_fem_coded'].mean().reset_index()

    fig = px.bar(
        fem_by_decade,
        x='decade',
        y='traditionally_fem_coded',
        title='Percentage of Traditionally Fem Coded Characters by Decade',
        labels={'traditionally_fem_coded': 'Percentage of Fem Coded Characters'},
    )
    st.plotly_chart(fig)