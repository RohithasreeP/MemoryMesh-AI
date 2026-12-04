
from resolution_engine import handle_conflict
from memory_engine import display_memories

print("\nMEMORYMESH CONFLICT RESOLUTION")
print("--------------------------------")

# First, test without approval
result = handle_conflict(
    entity="Server A",
    attribute="Python Version",
    new_value="3.12",
    source="System Administrator",
    confidence=0.99,
    approved=False
)

print("\nWITHOUT APPROVAL:")
print(result["message"])

# Now, test with approval
result = handle_conflict(
    entity="Server A",
    attribute="Python Version",
    new_value="3.12",
    source="System Administrator",
    confidence=0.99,
    approved=True
)

print("\nWITH APPROVAL:")
print(result["message"])

print("\nALL MEMORY RECORDS:")
for memory in display_memories():
    print(memory)
