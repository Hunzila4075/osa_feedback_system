from db_connector import DBConnector
from sentiment_engine import SentimentEngine

class FeedbackIntake:
    def __init__(self):
        self.db = DBConnector()
        self.engine = SentimentEngine()

    def submit_feedback(self, client_name, feedback_text):
        if not client_name or not feedback_text:
            print("Error: Client name and feedback text are required!")
            return None

        print("Receiving feedback from:", client_name)
        feedback_id, result = self.engine.process_feedback(client_name, feedback_text)

        print("Feedback intake complete!")
        print("Assigned Sentiment:", result["label"])
        print("Sentiment Score:", result["score"])
        print("------------------------------")

        return feedback_id, result


intake = FeedbackIntake()
intake.submit_feedback("Test Client", "The service was great, very satisfied!")
intake.submit_feedback("", "Some feedback")