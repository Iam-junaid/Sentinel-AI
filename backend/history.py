
import sqlite3
from datetime import datetime, timezone

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_NAME = str(BASE_DIR / "sentinel_history.db")


def initialize_database():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                input_text TEXT NOT NULL,
                scan_type TEXT NOT NULL,
                classification TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)


def save_scan(input_text, scan_type, classification, risk_score):
    timestamp = datetime.now(timezone.utc).isoformat()

    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            INSERT INTO scans
            (input_text, scan_type, classification, risk_score, timestamp)
            VALUES (?, ?, ?, ?, ?)
        """, (
            input_text,
            scan_type,
            classification,
            risk_score,
            timestamp
        ))


def get_history(limit=50):
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM scans
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        return [dict(row) for row in rows]


if __name__ == "__main__":
    initialize_database()

    save_scan(
        "https://www.google.com",
        "URL",
        "Low Risk",
        0
    )

    print(get_history())
