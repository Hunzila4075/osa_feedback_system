import mysql.connector

class DBConnector:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="osa_feedback"
        )
        self.cursor = self.conn.cursor()
        self.create_tables()
        print("Database Connected & Tables Created!")

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS feedback_log (
                feedback_id INT AUTO_INCREMENT PRIMARY KEY,
                client_name VARCHAR(150) NOT NULL,
                feedback_text TEXT NOT NULL,
                sentiment VARCHAR(10) DEFAULT NULL,
                sentiment_score DECIMAL(4,3) DEFAULT NULL,
                submitted_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS escalation_log (
                escalation_id INT AUTO_INCREMENT PRIMARY KEY,
                feedback_id INT NOT NULL,
                email_subject VARCHAR(255),
                email_body TEXT,
                status VARCHAR(20) DEFAULT 'PENDING',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (feedback_id) REFERENCES feedback_log(feedback_id)
            )
        """)
        self.conn.commit()

    def insert_feedback(self, client_name, feedback_text):
        self.cursor.execute(
            "INSERT INTO feedback_log (client_name, feedback_text) VALUES (%s, %s)",
            (client_name, feedback_text)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def update_sentiment(self, feedback_id, sentiment, score):
        self.cursor.execute(
            "UPDATE feedback_log SET sentiment=%s, sentiment_score=%s WHERE feedback_id=%s",
            (sentiment, score, feedback_id)
        )
        self.conn.commit()

    def get_all_feedback(self):
        self.cursor.execute("SELECT * FROM feedback_log")
        return self.cursor.fetchall()

    def get_all_escalations(self):
        self.cursor.execute("SELECT * FROM escalation_log")
        return self.cursor.fetchall()

    def close(self):
        self.cursor.close()
        self.conn.close()


db = DBConnector()