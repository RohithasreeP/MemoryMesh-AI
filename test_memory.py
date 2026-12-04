
from memory_engine import save_memory, display_memories

memory_id, is_new = save_memory(
    entity="Server A",
    attribute="Operating System",
    value="Windows Server 2022",
    source="System Administrator",
    confidence=0.95
)

if is_new:
    print("New memory saved!")
else:
    print("Duplicate memory detected! Not saved again.")

print("Memory ID:", memory_id)

print("\nALL STORED MEMORIES")

for memory in display_memories():
    print(memory)
