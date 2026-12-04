
from database import (
    initialize_database,
    add_memory,
    get_all_memories
)

def save_memory(entity, attribute, value,
                source="User input", confidence=1.0):

    initialize_database()

    existing_memories = get_all_memories()

    for memory in existing_memories:
        if (
            memory["entity"].lower() == entity.lower()
            and memory["attribute"].lower() == attribute.lower()
            and memory["value"].lower() == value.lower()
            and memory["status"] == "active"
        ):
            return memory["id"], False

    memory_id = add_memory(
        entity=entity,
        attribute=attribute,
        value=value,
        source=source,
        confidence=confidence
    )

    return memory_id, True




def display_memories():
    return get_all_memories()

from database import get_connection


def get_current_memory(entity, attribute):
    connection = get_connection()
    connection.row_factory = __import__("sqlite3").Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM memories
        WHERE LOWER(entity) = LOWER(?)
        AND LOWER(attribute) = LOWER(?)
        AND status = 'active'
        ORDER BY id DESC
        LIMIT 1
    """, (entity, attribute))

    result = cursor.fetchone()
    connection.close()

    return dict(result) if result else None


def get_memory_history(entity, attribute):
    connection = get_connection()
    connection.row_factory = __import__("sqlite3").Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM memories
        WHERE LOWER(entity) = LOWER(?)
        AND LOWER(attribute) = LOWER(?)
        ORDER BY id ASC
    """, (entity, attribute))

    results = [dict(row) for row in cursor.fetchall()]
    connection.close()

    return results
