CREATE TABLE IF NOT EXISTS feedback_log (
    feedback_id INT AUTO_INCREMENT PRIMARY KEY,
    client_name VARCHAR(150) NOT NULL,
    feedback_text TEXT NOT NULL,
    sentiment VARCHAR(10) DEFAULT NULL,
    sentiment_score DECIMAL(4,3) DEFAULT NULL,
    submitted_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS escalation_log (
    escalation_id INT AUTO_INCREMENT PRIMARY KEY,
    feedback_id INT NOT NULL,
    email_subject VARCHAR(255),
    email_body TEXT,
    status VARCHAR(20) DEFAULT 'PENDING',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (feedback_id) REFERENCES feedback_log(feedback_id)
);