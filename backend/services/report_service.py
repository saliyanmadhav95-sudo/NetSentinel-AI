from backend.database.repository import (
    get_detection_history,
    get_alerts
)


def generate_detection_summary():

    detections = get_detection_history(limit=1000)

    total = len(detections)

    anomalies = sum(
        1 for record in detections
        if record.get("anomaly_detected")
    )

    normal = total - anomalies

    scores = [
        record["risk_score"]
        for record in detections
        if record.get("risk_score") is not None
    ]

    average_score = (
        sum(scores) / len(scores)
        if scores else 0
    )

    return {
        "total_events_analyzed": total,
        "anomalies_detected": anomalies,
        "normal_events": normal,
        "anomaly_percentage": (
            round((anomalies / total) * 100, 2)
            if total else 0
        ),
        "average_risk_score": round(
            average_score, 2
        )
    }


def generate_alert_summary():

    alerts = get_alerts(limit=1000)

    return {
        "total_alerts": len(alerts),
        "alerts": alerts
    }


def generate_system_report():

    return {
        "detection_summary": generate_detection_summary(),
        "alert_summary": generate_alert_summary()
    }