
from database import (
    initialize_database,
    add_memory,
    get_all_memories
)

# Initialize database
initialize_database()

# Add a sample memory
memory_id = add_memory(
    entity="Server A",
    attribute="Python Version",
    value="3.10",
    source="System Administrator",
    confidence=1.0
)

print("Memory saved successfully!")
print("Memory ID:", memory_id)

# Display stored memories
memories = get_all_memories()

for memory in memories:
    print(memory)
