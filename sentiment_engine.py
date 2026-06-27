from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from db_connector import DBConnector

analyzer = SentimentIntensityAnalyzer()

class SentimentEngine:
    def __init__(self):
        self.db = DBConnector()

    def classify_sentiment(self, text):
        scores = analyzer.polarity_scores(text)
        compound = scores['compound']

        if compound >= 0.05:
            label = "Positive"
        elif compound <= -0.05:
            label = "Negative"
        else:
            label = "Neutral"

        return {"label": label, "score": compound}

    def process_feedback(self, client_name, feedback_text):
        print("Processing feedback for:", client_name)

        feedback_id = self.db.insert_feedback(client_name, feedback_text)
        result = self.classify_sentiment(feedback_text)

        self.db.update_sentiment(feedback_id, result["label"], result["score"])

        print("Feedback saved!")
        print("Sentiment:", result["label"])
        print("Score:", result["score"])
        print("------------------------------")

        return feedback_id, result