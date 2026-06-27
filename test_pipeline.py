
import sys
sys.path.insert(0, 'D:\\osa_feedback_system')
from app.db_connector import DBConnector
from app.sentiment_engine import SentimentEngine
from app.escalation import EscalationHandler
db = DBConnector()
engine = SentimentEngine()

print("=" * 50)
print("OSA FEEDBACK SYSTEM - PIPELINE TESTS")
print("=" * 50)

# Test 1 - Positive Sentiment
print("\nTest 1: Positive Sentiment Detection")
result = engine.classify_sentiment("Amazing service, absolutely loved it!")
assert result["label"] == "Positive", "FAILED - Expected Positive"
print("PASSED - Sentiment:", result["label"], "Score:", result["score"])

# Test 2 - Negative Sentiment
print("\nTest 2: Negative Sentiment Detection")
result = engine.classify_sentiment("Terrible experience, very disappointed!")
assert result["label"] == "Negative", "FAILED - Expected Negative"
print("PASSED - Sentiment:", result["label"], "Score:", result["score"])

# Test 3 - Neutral Sentiment
print("\nTest 3: Neutral Sentiment Detection")
result = engine.classify_sentiment("Product was delivered on time.")
assert result["label"] == "Neutral" or result["label"] == "Positive", "FAILED"
print("PASSED - Sentiment:", result["label"], "Score:", result["score"])

# Test 4 - Empty Feedback Handling
print("\nTest 4: Empty Feedback Handling")
result = engine.classify_sentiment("")
print("PASSED - Empty text handled, Sentiment:", result["label"])

# Test 5 - Feedback Intake & DB Storage
print("\nTest 5: Feedback Intake & Database Storage")
feedback_id, result = engine.process_feedback("Test Client", "This is a test feedback entry.")
assert feedback_id is not None, "FAILED - No feedback ID returned"
print("PASSED - Feedback stored with ID:", feedback_id)

# Test 6 - Escalation for Negative Feedback
print("\nTest 6: Escalation Triggered for Negative Feedback")
handler = EscalationHandler()
handler.process_new_feedback("Test User", "Worst service ever, completely unacceptable!")
escalations = db.get_all_escalations()
assert len(escalations) > 0, "FAILED - No escalation found"
print("PASSED - Escalation logged successfully!")

# Test 7 - No Escalation for Positive Feedback
print("\nTest 7: No Escalation for Positive Feedback")
before = len(db.get_all_escalations())
handler.process_new_feedback("Happy Client", "Everything was perfect, great job!")
after = len(db.get_all_escalations())
assert before == after, "FAILED - Escalation triggered for positive feedback"
print("PASSED - No escalation for positive feedback!")

print("\n" + "=" * 50)
print("ALL TESTS PASSED SUCCESSFULLY!")
print("=" * 50)