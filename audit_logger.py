
import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

AUDIT_DB = DATA_DIR / "audit.db"


def initialize_audit_database():

    connection = sqlite3.connect(AUDIT_DB)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            entity TEXT,
            details TEXT,
            timestamp TEXT
        )
    """)

    connection.commit()
    connection.close()


def log_action(action, entity, details):

    initialize_audit_database()

    connection = sqlite3.connect(AUDIT_DB)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO audit_logs
        (action, entity, details, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        action,
        entity,
        details,
        datetime.now().isoformat(timespec="seconds")
    ))

    connection.commit()
    connection.close()


def get_audit_logs():

    initialize_audit_database()

    connection = sqlite3.connect(AUDIT_DB)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM audit_logs
        ORDER BY id DESC
    """)

    logs = cursor.fetchall()
    connection.close()

    return logs
