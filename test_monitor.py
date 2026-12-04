
from memory_monitor import get_monitoring_summary

result = get_monitoring_summary()

print("\n===== MEMORYMESH AUTOMATIC MONITOR =====\n")

print("Total Alerts:", result["total_alerts"])
print("Warnings:", result["critical_alerts"])
print("Information Alerts:", result["information_alerts"])

print("\n===== DETECTED ALERTS =====\n")

for alert in result["alerts"]:

    print("Level:", alert["level"])
    print("Title:", alert["title"])
    print("Message:", alert["message"])
    print("Recommended Action:", alert["action"])

    print("-" * 50)
