## Architecture Diagram
Raw Feedback Submitted
        ↓
intake.py (FeedbackIntake class)
        ↓
db_connector.py (DBConnector - stores to MySQL)
        ↓
sentiment_engine.py (VADER - classifies sentiment)
        ↓
escalation.py (EscalationHandler - drafts email if Negative)
        ↓
dashboard.py (Streamlit - visualizes all data live)
        ↓
MySQL Database (feedback_log + escalation_log)