import streamlit as st
import plotly.express as px

def render_masc_strategic(df):
    st.header("Hypothesis: Traditionally Feminine Characters are more strategic")
    st.write("I hypothesize that characters with traditionally feminine traits are more likely to be portrayed as strategically intelligent compared to characters with traditionally masculine traits.")

    masc_strategic = df.groupby('traditionally_fem_coded')['strategic_intelligence'].mean().reset_index()

    fig = px.bar(
        masc_strategic,
        y='traditionally_fem_coded',
        x='strategic_intelligence',
        title='Average Strategic Intelligence by Feminine Traits',
        labels={'traditionally_fem_coded': 'Presence of Traditionally Feminine Traits', 'strategic_intelligence': 'Average Strategic Intelligence'},
    )
    st.plotly_chart(fig)