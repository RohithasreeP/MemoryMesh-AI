
import sqlite3
from pathlib import Path

# Create the data folder automatically
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "memorymesh.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entity TEXT NOT NULL,
            attribute TEXT NOT NULL,
            value TEXT NOT NULL,
            source TEXT,
            confidence REAL DEFAULT 1.0,
            status TEXT DEFAULT 'active',
            valid_from TEXT,
            valid_to TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_memory(entity, attribute, value, source="User input",
               confidence=1.0, valid_from=None):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO memories
        (entity, attribute, value, source, confidence, valid_from)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (entity, attribute, value, source, confidence, valid_from))

    connection.commit()
    memory_id = cursor.lastrowid
    connection.close()

    return memory_id


def get_all_memories():
    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM memories
        ORDER BY id DESC
    """)

    memories = [dict(row) for row in cursor.fetchall()]
    connection.close()

    return memories

def resolve_memory(entity, attribute, new_value, source,
                   confidence=1.0):
    connection = get_connection()
    cursor = connection.cursor()

    # Mark existing active memories as historical
    cursor.execute("""
        UPDATE memories
        SET status = 'historical',
            valid_to = CURRENT_TIMESTAMP
        WHERE LOWER(entity) = LOWER(?)
        AND LOWER(attribute) = LOWER(?)
        AND status = 'active'
    """, (entity, attribute))

    # Save the new information as active
    cursor.execute("""
        INSERT INTO memories
        (entity, attribute, value, source, confidence,
         status, valid_from)
        VALUES (?, ?, ?, ?, ?, 'active', CURRENT_TIMESTAMP)
    """, (entity, attribute, new_value, source, confidence))

    new_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return new_id
