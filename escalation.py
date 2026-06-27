from db_connector import DBConnector
from sentiment_engine import SentimentEngine

class EscalationHandler:
    def __init__(self):
        self.db = DBConnector()
        self.engine = SentimentEngine()

    def draft_resolution_email(self, client_name, feedback_text):
        subject = f"Urgent: Resolution Required for {client_name}'s Feedback"
        body = (
            f"Dear Support Team,\n\n"
            f"Client {client_name} submitted feedback flagged as NEGATIVE:\n"
            f'"{feedback_text}"\n\n'
            f"Please reach out within 24 hours to address this concern.\n\n"
            f"— Automated Escalation System, OSA Client Portal"
        )
        return {"subject": subject, "body": body}

    def handle_negative_feedback(self, feedback_id, client_name, feedback_text):
        email = self.draft_resolution_email(client_name, feedback_text)
        self.db.cursor.execute(
            "INSERT INTO escalation_log (feedback_id, email_subject, email_body) "
            "VALUES (%s, %s, %s)",
            (feedback_id, email["subject"], email["body"])
        )
        self.db.conn.commit()
        print("Escalation email drafted and logged!")
        print("Subject:", email["subject"])
        print("Body:")
        print(email["body"])
        print("------------------------------")

    def process_new_feedback(self, client_name, feedback_text):
        print("Processing:", client_name)
        feedback_id, result = self.engine.process_feedback(client_name, feedback_text)

        if result["label"] == "Negative":
            print("Negative feedback detected — escalating!")
            self.handle_negative_feedback(feedback_id, client_name, feedback_text)
        else:
            print("No escalation needed for this feedback.")
            print("------------------------------")



