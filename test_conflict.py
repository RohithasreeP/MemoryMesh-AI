
from conflict_detector import detect_conflict

result = detect_conflict(
    entity="Server A",
    attribute="Python Version",
    new_value="3.10"
)yes it woeking tell me all 

print("\nMEMORY CONFLICT ANALYSIS")
print("------------------------")

print(result["message"])

if result.get("conflict"):

    print("\nExisting information:")

    for memory in result["existing_memories"]:
        print("Old value:", memory["value"])
        print("Source:", memory["source"])

    print("\nNew information:")
    print(result["new_value"])

elif result.get("duplicate"):
    print("No new memory required.")

else:
    print("No conflict found.")
