from core.db import cursor, connection
def create_tables():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY
AUTOINCREMENT,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
""")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS debts (
            id INTEGER PRIMARY KEY
AUTOINCREMENT,
            user_id INTEGER,
            person_name TEXT,
            amount REAL,
            type TEXT,
            FOREIGN KEY(user_id)
REFERENCES users(id)
        )
    """)
    connection.commit()