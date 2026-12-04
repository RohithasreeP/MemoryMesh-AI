
from insights_engine import generate_memory_insights

insights = generate_memory_insights()

print("\n===== MEMORYMESH SMART INSIGHTS =====\n")

for index, insight in enumerate(insights, start=1):

    print(f"INSIGHT {index}")
    print("Type:", insight["type"])
    print("Title:", insight["title"])
    print("Details:", insight["details"])
    print("Recommendation:", insight["recommendation"])
    print("-" * 50)
