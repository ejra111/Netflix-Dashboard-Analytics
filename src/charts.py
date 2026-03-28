import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
pio.templates.default = "plotly_white"

def content_type_chart(df):
    data = (df['type']
            .value_counts()
            .reset_index()
    )
    data.columns = ['type', 'count']

    fig = px.pie(
        data,
        names='type',
        values='count',
        hole=0.55,
        title="Content Type Composition",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig.update_traces(
        textinfo='percent+label'
    )

    return fig

def chart_release_trends(df):
    data = ( df.groupby('release_year')
            .size()
            .reset_index(name='total')
            .sort_values('release_year')
    )

    fig = px.line(
        data,
        x='release_year',
        y='total',
        title="Netflix Content Growth Over Time",
        markers=True,
        labels={
            "release_year": "Release Year",
            "total": "Number of Titles"
        }
    )

    fig.update_layout(hovermode="x unified")

    return fig

def chart_type_evolution(df):
    data = (
        df.groupby(['year_added', 'type'])
        .size()
        .reset_index(name='count')
    )

    fig = px.area(
        data,
        x='year_added',
        y='count',
        color='type',
        title="Content Strategy Evolution (Movies VS TV Shows)",
        color_discrete_sequence=px.colors.qualitative.Set3
    )

    return fig

def chart_top_countries(df):
    country_df = df.copy()
    country_df['country'] = country_df['country'].fillna("Unknown")

    country_df['country'] = country_df['country'].str.split(',')
    country_df = country_df.explode('country')
    country_df['country'] = country_df['country'].str.strip()

    data = (
        df['country']
        .value_counts()
        .head(10)
        .reset_index()
    )

    data.columns = ['country', 'count']

    fig = px.bar(
        data,
        x='count',
        y='country',
        title="Top Producing Countries on Netflix",
        text='count'
    )

    fig.update_layout(
        yaxis={'categoryorder': 'total ascending'}
    )

    return fig


def chart_duration_distribution(df):
    
    fig = px.histogram(
        df,
        x = 'duration_num',
        nbins = 30,
        title = " Content Duration Distribution"
    )

    median_val = df['duration_num'].median()

    fig.add_vline(
        x=median_val,
        line_dash="dash",
        annotation_text=f"Median: {int(median_val)}",
        annotation_position="top"
    )

    return fig

def preprocess_genre(df):
    genre_df = df.copy()

    genre_df['listed_in'] = genre_df['listed_in'].astype(str)

    genre_df['listed_in'] = (
        genre_df['listed_in']
        .str.replace(r"[\[\]]", "", regex = True)
    )

    genre_df['listed_in'] = genre_df['listed_in'].str.split(',')
    genre_df = genre_df.explode('listed_in')
    genre_df['listed_in'] = genre_df['listed_in'].str.strip()

    return genre_df

def chart_top_genres(df):

    genre_df = preprocess_genre(df)

    data = (
        genre_df['listed_in']
        .value_counts()
        .head(10)
        .reset_index()
    )

    data.columns = ['genre', 'count']

    fig = px.bar(
        data,
        x = 'count',
        y = 'genre',
        orientation = 'h',
        title = "Top Netflix Genres",
        text = 'count'
    )

    fig.update_layout(
        yaxis={'categoryorder': 'total ascending'}
    )

    return fig


def genre_trend_over_time(df):
    genre_df = preprocess_genre(df)

    data = (
        df.groupby(['year_added', 'listed_in'])
        .size()
        .reset_index(name='count')
    )

    top_genres = (
        genre_df['listed_in']
        .value_counts()
        .head(5)
        .index
    )

    data = data[data['listed_in'].isin(top_genres)]

    fig = px.line(
        data,
        x = 'year_added',
        y = 'count',
        color = 'listed_in',
        title = "Top Genre Trends Over Time",
        markers = True
    )

    fig.update_layout(hovermode="x unified")
    
    return fig