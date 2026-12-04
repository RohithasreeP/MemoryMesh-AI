
from ai_conflict_engine import analyse_memory_conflict

result = analyse_memory_conflict(
    entity="Server A",
    attribute="Python Version",
    old_value="3.10",
    new_value="3.12",
    source="System Administrator"
)

print("\n===== MEMORYMESH AI CONFLICT ANALYSIS =====\n")
print(result)
