import sqlite3

DATABASE_NAME = "restaurante.db"

def get_db():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def create_tables():
    tables = [
        """CREATE TABLE IF NOT EXISTS microbit(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hw_uid TEXT NOT NULL UNIQUE,
            tipo TEXT NOT NULL CHECK (tipo IN ('MESA','CLIENTE','CENTRAL'))
        );"""
    ]

    db = get_db()
    cursor = db.cursor()
    for table in tables:
        cursor.execute(table)
    db.commit()

