import sqlite3
import os

db_path = os.path.join(
    os.path.dirname(__file__),
    "vehicle_logs.db"
)


def init_db():
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        speed INTEGER,
        rpm INTEGER,
        fuel_rate REAL,
        emission REAL,
        behavior TEXT,
        eco_score INTEGER,
        suggestion TEXT
    )
    """)

    conn.commit()
    conn.close()


def log_data(data):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO logs
    (speed, rpm, fuel_rate, emission, behavior, eco_score, suggestion)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["speed"],
        data["rpm"],
        data["fuel_rate"],
        data["emission"],
        data["behavior"],
        data["eco_score"],
        data["suggestion"]
    ))

    conn.commit()
    conn.close()