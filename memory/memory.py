import sqlite3

DATABASE = 'database/chat.db'

def create_table():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
       CREATE TABLE IF NOT EXISTS reports (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            topic TEXT,

            report TEXT,

            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

        )'''
        )
    conn.commit()
    conn.close()

def save_conversation(question, answer):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO conversations (question, answer) VALUES (?, ?)
    ''', (question, answer))
    conn.commit()
    conn.close()

def get_recent_conversations(limit=5):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT question, answer, timestamp FROM conversations ORDER BY timestamp DESC LIMIT ?
    ''', (limit,))
    conversations = cursor.fetchall()
    conn.close()
    return conversations

def save_report(topic, report):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reports (topic, report) VALUES (?, ?)
    ''', (topic, report))
    conn.commit()
    conn.close()

