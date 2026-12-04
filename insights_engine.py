
from memory_engine import display_memories


def generate_memory_insights():

    memories = display_memories()

    if not memories:
        return [{
            "type": "Information",
            "title": "No memories available",
            "details": "Add some memories to generate insights.",
            "recommendation": "Use the Add Memory page."
        }]

    grouped_memories = {}

    for memory in memories:

        entity = memory["entity"]
        attribute = memory["attribute"]

        key = (entity, attribute)

        if key not in grouped_memories:
            grouped_memories[key] = []

        grouped_memories[key].append(memory)

    insights = []

    for (entity, attribute), records in grouped_memories.items():

        active_records = [
            record for record in records
            if str(record.get("status", "")).lower()
            in ["active", "current"]
        ]

        historical_records = [
            record for record in records
            if str(record.get("status", "")).lower()
            in ["historical", "previous", "inactive", "old"]
        ]

        if active_records and historical_records:

            current_value = active_records[-1]["value"]
            previous_value = historical_records[-1]["value"]

            if str(current_value) != str(previous_value):

                insights.append({
                    "type": "Memory Update",
                    "title": f"{attribute} changed for {entity}",
                    "details": (
                        f"Previous value: {previous_value}. "
                        f"Current value: {current_value}."
                    ),
                    "recommendation": (
                        "Review dependent applications and "
                        "check compatibility with the new value."
                    )
                })

        elif historical_records and not active_records:

            insights.append({
                "type": "Review Required",
                "title": f"{attribute} needs attention for {entity}",
                "details": (
                    "Only historical records were found. "
                    "There is no active record."
                ),
                "recommendation": (
                    "Verify the latest information and add "
                    "a new active memory if necessary."
                )
            })

        elif len(active_records) > 1:

            values = {
                str(record["value"])
                for record in active_records
            }

            if len(values) > 1:

                insights.append({
                    "type": "Possible Conflict",
                    "title": f"Multiple active values for {entity}",
                    "details": (
                        f"{attribute} has multiple active values: "
                        + ", ".join(sorted(values))
                    ),
                    "recommendation": (
                        "Review the records and resolve the conflict."
                    )
                })

    if not insights:
        insights.append({
            "type": "Healthy",
            "title": "No major memory changes detected",
            "details": "No outdated records or changes were identified.",
            "recommendation": "Continue monitoring your stored memories."
        })

    return insights
