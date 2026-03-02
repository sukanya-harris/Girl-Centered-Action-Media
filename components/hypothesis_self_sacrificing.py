import streamlit as st
import plotly.express as px

def render_hypothesis_self_sacrificing(df):
    st.header('Hypothesis: More Self-Sacrificing Characters Over Time')
    st.write("I hypothesize that modern heroines are more likely to be self-sacrificing than heroines in earlier decades.")
    
    self_sacrificing_by_decade = df.groupby('decade')['self_sacrificing'].mean().reset_index()

    fig = px.line(
        self_sacrificing_by_decade,
        x='decade',
        y='self_sacrificing',
        title='Percentage of Self-Sacrificing Characters by Decade',
        labels={'self_sacrificing': 'Percentage of Self-Sacrificing Characters'},
    )
    st.plotly_chart(fig)