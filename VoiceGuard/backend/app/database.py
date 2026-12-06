import sqlite3
from .config import DATABASE_PATH

def init_db():
    with sqlite3.connect(DATABASE_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")
        conn.commit()

def save_detection(filename, prediction, confidence):
    with sqlite3.connect(DATABASE_PATH) as conn:
        cur = conn.execute(
            "INSERT INTO detections(filename,prediction,confidence) VALUES(?,?,?)",
            (filename, prediction, confidence)
        )
        conn.commit()
        return cur.lastrowid

def recent_detections(limit=20):
    with sqlite3.connect(DATABASE_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id,filename,prediction,confidence,created_at FROM detections ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
        return [dict(row) for row in rows]
