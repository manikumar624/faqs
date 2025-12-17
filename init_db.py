import sqlite3

def init_db():
    conn = sqlite3.connect('faqs.db')
    cursor = conn.cursor()
    
    # Create Table with Category support
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS faqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            category TEXT DEFAULT 'General'
        )
    ''')
    
    # Insert initial sample data
    sample_faqs = [
        ("How do I reset my password?", "Go to settings and click 'Reset Password'.", "Account"),
        ("What is your refund policy?", "We offer a 30-day money-back guarantee.", "Billing"),
        ("How to contact support?", "Email us at support@example.com.", "General")
    ]
    
    cursor.executemany('INSERT INTO faqs (question, answer, category) VALUES (?, ?, ?)', sample_faqs)
    conn.commit()
    conn.close()
    print("✅ Database initialized (faqs.db created).")

if __name__ == '__main__':
    init_db()