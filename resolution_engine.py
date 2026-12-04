
from conflict_detector import detect_conflict
from database import resolve_memory


def handle_conflict(entity, attribute, new_value,
                    source, confidence=1.0,
                    approved=False):

    result = detect_conflict(entity, attribute, new_value)

    if result.get("duplicate"):
        return {
            "success": False,
            "message": "This information already exists."
        }

    if not result.get("conflict"):
        if not approved:
            return {
                "success": False,
                "message": "Approval required before saving."
            }

    if not approved:
        return {
            "success": False,
            "message": "Conflict detected. Human approval required.",
            "conflict": result
        }

    memory_id = resolve_memory(
        entity=entity,
        attribute=attribute,
        new_value=new_value,
        source=source,
        confidence=confidence
    )

    return {
        "success": True,
        "message": "Memory successfully updated!",
        "memory_id": memory_id
    }
