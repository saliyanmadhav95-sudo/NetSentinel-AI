from backend.database.repository import (
    get_alerts,
    update_alert_status
)


def fetch_alerts(limit=100):

    return get_alerts(limit=limit)


def change_alert_status(alert_id, status):

    return update_alert_status(
        alert_id=alert_id,
        status=status
    )


def get_alert_summary():

    alerts = get_alerts(limit=1000)

    summary = {
        "total": len(alerts),
        "new": 0,
        "under_review": 0,
        "resolved": 0,
        "false_positive": 0,
        "critical": 0,
        "high": 0,
        "medium": 0,
        "low": 0
    }

    for alert in alerts:

        status = str(
            alert.get("status", "")
        ).upper()

        severity = str(
            alert.get("severity", "")
        ).upper()

        if status == "NEW":
            summary["new"] += 1

        elif status == "UNDER_REVIEW":
            summary["under_review"] += 1

        elif status == "RESOLVED":
            summary["resolved"] += 1

        elif status == "FALSE_POSITIVE":
            summary["false_positive"] += 1

        if severity in summary:
            summary[severity.lower()] += 1

    return summary