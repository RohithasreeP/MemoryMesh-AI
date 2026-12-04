
from database import get_all_memories


def detect_conflict(entity, attribute, new_value):

    memories = get_all_memories()

    matching_memories = []

    for memory in memories:

        if (
            memory["entity"].strip().lower() == entity.strip().lower()
            and memory["attribute"].strip().lower() == attribute.strip().lower()
            and memory["status"] == "active"
        ):
            matching_memories.append(memory)

    # No previous information exists
    if not matching_memories:
        return {
            "conflict": False,
            "message": "No existing memory found."
        }

    # Check whether the same value already exists
    for memory in matching_memories:
        if memory["value"].strip().lower() == new_value.strip().lower():
            return {
                "conflict": False,
                "duplicate": True,
                "message": "This information already exists."
            }

    # Different values exist for the same entity and attribute
    return {
        "conflict": True,
        "duplicate": False,
        "existing_memories": matching_memories,
        "new_value": new_value,
        "message": "Conflicting information detected!"
    }
