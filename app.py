import streamlit as st

from src.data_loader import load_data
from src.charts import *

st.set_page_config(
    page_title="Netflix Dashboard",
    layout="wide",
)


df = load_data()
st.title("Netflix Dashboard Analytics")

k1, k2, k3, k4, k5 = st.columns([1,1,1,1,1.4])

k1.metric("Movie Titles", len(df))

k2.metric(
    "Total Movies",
    (df['type'] == "Movie").sum() 
)

k3.metric(
    "Total TV Shows",
    (df['type'] == "TV Show").sum()
)

k4.metric(
    "Countries",
    df['country'].nunique()
)

k5.metric(
    "Top Genre",
    preprocess_genre(df)['listed_in'].mode()[0]
)

st.plotly_chart(chart_release_trends(df), use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(content_type_chart(df), use_container_width=True)

with col2:
    st.plotly_chart(chart_type_evolution(df), use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    st.plotly_chart(chart_top_genres(df), use_container_width=True)

with col4:
    st.plotly_chart(chart_top_countries(df), use_container_width=True)

st.plotly_chart(genre_trend_over_time(df), use_container_width=True)




