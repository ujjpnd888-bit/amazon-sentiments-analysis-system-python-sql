# visualization.py
# Create visualizations

import plotly.express as px


def sentiment_pie_chart(df):
    counts = df["Sentiment"].value_counts()
    fig = px.pie(
        values=counts.values,
        names=counts.index,
        title="Sentiment Distribution"
    )
    return fig
