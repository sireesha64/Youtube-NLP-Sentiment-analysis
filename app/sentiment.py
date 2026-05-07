from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

# Ensure vader lexicon is downloaded
nltk.download('vader_lexicon')

sia = SentimentIntensityAnalyzer()

def analyze_sentiment(comments):

    results = []

    for comment in comments:
        score = sia.polarity_scores(comment)
        compound = score["compound"]

        if compound >= 0.05:
            sentiment = "Positive"
        elif compound <= -0.05:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        results.append({
            "comment": comment,
            "sentiment": sentiment,
            "score": compound
        })

    return results
