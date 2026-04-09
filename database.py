import sqlite3

def save_result(user_id, state):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        user_id TEXT,
        symptoms TEXT,
        duration TEXT
    )
    """)

    cursor.execute("""
    INSERT INTO records VALUES (?, ?, ?)
    """, (user_id, str(state["symptoms"]), state["duration"]))

    conn.commit()
    conn.close()