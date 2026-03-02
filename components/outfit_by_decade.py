import pandas as pd
import plotly.express as px

def outfit_color_heatmap(df):
    # Create pivot table
    pivot = (
        df
        .groupby(["decade", "primary_outfit_color"])
        .size()
        .reset_index(name="count")
        .pivot(index="primary_outfit_color",
                columns="decade",
                values="count")
        .fillna(0)
    )

    fig = px.imshow(
        pivot,
        labels=dict(x="Decade", y="Outfit Color", color="Character Count"),
        aspect="auto",
        title="Evolution of Magical Girl Outfit Colors by Decade ✨"
    )

    fig.update_layout(
        xaxis_title="Decade",
        yaxis_title="Outfit Color",
    )

    return fig