from fastapi import FastAPI
from app.youtube_api import fetch_comments
from app.sentiment import analyze_sentiment
from app.utils import safe_percentage

app = FastAPI(title="YouTube Sentiment Analysis API")

@app.get("/analyze/")
def analyze(url: str, limit: int = 500):

    comments = fetch_comments(url, limit=limit)

    if not comments:
        return {"error": "No comments found"}

    results = analyze_sentiment(comments)

    positive = sum(1 for r in results if r["sentiment"] == "Positive")
    negative = sum(1 for r in results if r["sentiment"] == "Negative")
    neutral = sum(1 for r in results if r["sentiment"] == "Neutral")

    return {
    "total_comments": len(results),
    "positive": positive,
    "negative": negative,
    "neutral": neutral,
    "positive_percentage": safe_percentage(positive, len(results)),
    "negative_percentage": safe_percentage(negative, len(results)),
    "neutral_percentage": safe_percentage(neutral, len(results)),
    "details": results
}
@app.get("/")
def home():
    return {"message": "YouTube Sentiment API is running"}

