import pandas as pd
import plotly.express as px

def load_data():
    df = pd.read_csv("data/characters_analysis.csv")

    binary_columns = [
        "optimistic",
        "reserved",
        "emotion_driven",
        "leader",
        "self_sacrificing",
        "rebellious",
        "nurturing",
        "strategic_intelligence",
        "academic_intelligence",
        "technical_skill",
        "central_romantic_arc",
        "romance_drives_decisions",
        "trauma_driven",
        "corruption_arc",
        "traditionally_fem_coded",
        "traditionally_masc_coded",
    ]

    for col in binary_columns:
        df[col] = df[col].astype(int)
    return df
