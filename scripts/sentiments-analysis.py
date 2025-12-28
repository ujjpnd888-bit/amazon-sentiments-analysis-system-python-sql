# sentiment_analysis.py
# Perform sentiment analysis using VADER

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from config import POSITIVE_THRESHOLD, NEGATIVE_THRESHOLD

analyzer = SentimentIntensityAnalyzer()


def analyze_sentiment(text):
    score = analyzer.polarity_scores(text)["compound"]

    if score > POSITIVE_THRESHOLD:
        return "Positive"
    elif score < NEGATIVE_THRESHOLD:
        return "Negative"
    else:
        return "Neutral"


def apply_sentiment(df):
    df["Sentiment"] = df["Opinion"].apply(analyze_sentiment)
    return df
