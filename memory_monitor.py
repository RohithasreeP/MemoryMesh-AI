
from insights_engine import generate_memory_insights


def monitor_memories():

    insights = generate_memory_insights()

    alerts = []

    for insight in insights:

        if insight["type"] == "Memory Update":

            alerts.append({
                "level": "INFO",
                "title": insight["title"],
                "message": insight["details"],
                "action": insight["recommendation"]
            })

        elif insight["type"] == "Possible Conflict":

            alerts.append({
                "level": "WARNING",
                "title": insight["title"],
                "message": insight["details"],
                "action": insight["recommendation"]
            })

        elif insight["type"] == "Review Required":

            alerts.append({
                "level": "WARNING",
                "title": insight["title"],
                "message": insight["details"],
                "action": insight["recommendation"]
            })

    return alerts


def get_monitoring_summary():

    alerts = monitor_memories()

    return {
        "total_alerts": len(alerts),
        "critical_alerts": sum(
            1 for alert in alerts
            if alert["level"] == "WARNING"
        ),
        "information_alerts": sum(
            1 for alert in alerts
            if alert["level"] == "INFO"
        ),
        "alerts": alerts
    }
