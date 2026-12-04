
from memory_engine import (
    get_current_memory,
    get_memory_history
)

entity = "Server A"
attribute = "Python Version"

print("\nCURRENT MEMORY")
print("----------------")

current = get_current_memory(entity, attribute)

if current:
    print("Current Version:", current["value"])
    print("Status:", current["status"])
else:
    print("No current memory found.")

print("\nMEMORY HISTORY")
print("----------------")

history = get_memory_history(entity, attribute)

for memory in history:
    print(
        "Version:", memory["value"],
        "| Status:", memory["status"],
        "| Source:", memory["source"]
    )
