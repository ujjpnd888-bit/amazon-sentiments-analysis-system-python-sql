# app.py
# Streamlit dashboard application

import streamlit as st
from data_ingestion import fetch_data
from data_cleaning import clean_data
from sentiment_analysis import apply_sentiment
from data_export import export_to_csv
from visualization import sentiment_pie_chart
from utils import log_message

st.set_page_config(page_title="Sentiment Analysis Dashboard")

st.title("📊 Sentiment Analysis Dashboard")

if st.button("Run Sentiment Analysis"):
    log_message("Fetching data...")
    df = fetch_data()

    log_message("Cleaning data...")
    df = clean_data(df)

    log_message("Applying sentiment analysis...")
    df = apply_sentiment(df)

    log_message("Exporting results...")
    export_to_csv(df)

    st.success("Analysis completed successfully!")

    st.subheader("Sentiment Distribution")
    fig = sentiment_pie_chart(df)
    st.plotly_chart(fig)

    st.subheader("Analyzed Data")
    st.dataframe(df)
