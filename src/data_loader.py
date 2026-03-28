import pandas as pd
import streamlit as st
from pathlib import Path

@st.cache_data
def load_data():

    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_PATH = BASE_DIR / "data" / "netflix_titles_cleaned.csv"
    
    df = pd.read_csv(DATA_PATH)

    df['date_added'] = pd.to_datetime(
        df['date_added'], errors='coerce'
    )

    df['year_added'] = df['date_added'].dt.year
    df['month_added'] = df['date_added'].dt.month_name()

    df['country'] = df['country'].fillna('Unknown')
    df['director'] = df['director'].fillna('Unknown')
    df['cast'] = df['cast'].fillna('Unknown')

    df['duration_num'] = (
        df['duration'].str.extract('(\d+)').astype(float)
    )

    return df