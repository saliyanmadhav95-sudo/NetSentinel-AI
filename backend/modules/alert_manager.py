from datetime import datetime, timezone
from uuid import uuid4


# ==========================================
# NETSENTINEL AI - ALERT MANAGEMENT SYSTEM
# ==========================================


VALID_STATUSES = ["NEW", "REVIEWED", "RESOLVED"]

VALID_SEVERITIES = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]


def determine_severity(risk_score):
    """Determine alert severity from a risk score."""

    if risk_score >= 80:
        return "CRITICAL"

    elif risk_score >= 60:
        return "HIGH"

    elif risk_score >= 30:
        return "MEDIUM"

    else:
        return "LOW"


def create_alert(event, risk_result, explanation=None):
    """Create a structured alert for a network event."""

    risk_score = risk_result.get("risk_score", 0)

    severity = risk_result.get(
        "risk_level",
        determine_severity(risk_score)
    )

    reasons = risk_result.get("reasons", [])

    # Create unique alert ID
    alert_id = str(uuid4())[:8].upper()

    # Current UTC timestamp
    timestamp = datetime.now(timezone.utc).isoformat()

    # Generate description
    if reasons:
        description = "; ".join(reasons)
    else:
        description = "Unusual activity indicators detected."

    # Default recommendation
    recommendations = {
        "LOW": "Continue routine monitoring.",
        "MEDIUM": "Review the event for unusual patterns.",
        "HIGH": "Prioritize this event for human review.",
        "CRITICAL": "Promptly review this event and follow institutional security procedures."
    }

    alert = {
        "alert_id": alert_id,
        "timestamp": timestamp,
        "device_id": event.get("device_id", "UNKNOWN"),
        "event_id": event.get("event_id", "UNKNOWN"),
        "severity": severity,
        "risk_score": risk_score,
        "description": description,
        "reasons": reasons,
        "recommended_action": recommendations.get(
            severity,
            "Review this event."
        ),
        "status": "NEW",
        "explanation": explanation,
    }

    return alert


# ==========================================
# ALERT STATUS MANAGEMENT
# ==========================================

def update_alert_status(alert, new_status):
    """Update the status of an alert."""

    new_status = new_status.upper()

    if new_status not in VALID_STATUSES:
        raise ValueError(
            f"Invalid status: {new_status}. "
            f"Allowed statuses: {VALID_STATUSES}"
        )

    alert["status"] = new_status

    alert["last_updated"] = datetime.now(
        timezone.utc
    ).isoformat()

    return alert


# ==========================================
# FILTERING
# ==========================================

def filter_alerts_by_severity(alerts, severity):
    """Filter alerts using severity."""

    severity = severity.upper()

    return [
        alert for alert in alerts
        if alert.get("severity") == severity
    ]


def filter_alerts_by_status(alerts, status):
    """Filter alerts using status."""

    status = status.upper()

    return [
        alert for alert in alerts
        if alert.get("status") == status
    ]


def filter_alerts_by_device(alerts, device_id):
    """Find alerts associated with a device."""

    return [
        alert for alert in alerts
        if alert.get("device_id") == device_id
    ]


# ==========================================
# ALERT SUMMARY
# ==========================================

def generate_alert_summary(alerts):
    """Generate statistics for the alert collection."""

    total_alerts = len(alerts)

    summary = {
        "total_alerts": total_alerts,
        "critical": 0,
        "high": 0,
        "medium": 0,
        "low": 0,
        "new": 0,
        "reviewed": 0,
        "resolved": 0,
    }

    for alert in alerts:

        severity = alert.get("severity", "").lower()
        status = alert.get("status", "").lower()

        if severity in summary:
            summary[severity] += 1

        if status in summary:
            summary[status] += 1

    return summary


# ==========================================
# PRINT ALERT
# ==========================================

def print_alert_report(alert):
    """Display a formatted alert report."""

    print("\n" + "=" * 55)
    print("NETSENTINEL AI - SECURITY ALERT")
    print("=" * 55)

    print(f"Alert ID       : {alert['alert_id']}")
    print(f"Event ID       : {alert['event_id']}")
    print(f"Device ID      : {alert['device_id']}")
    print(f"Timestamp      : {alert['timestamp']}")
    print(f"Severity       : {alert['severity']}")
    print(f"Risk Score     : {alert['risk_score']}/100")
    print(f"Status         : {alert['status']}")

    print("\nDescription:")
    print(alert["description"])

    print("\nRecommended Action:")
    print(alert["recommended_action"])

    print("=" * 55)


# ==========================================
# PRINT SUMMARY
# ==========================================

def print_alert_summary(summary):
    """Display alert statistics."""

    print("\n" + "=" * 45)
    print("NETSENTINEL AI - ALERT STATISTICS")
    print("=" * 45)

    print(f"Total Alerts : {summary['total_alerts']}")
    print(f"Critical    : {summary['critical']}")
    print(f"High        : {summary['high']}")
    print(f"Medium      : {summary['medium']}")
    print(f"Low         : {summary['low']}")

    print("\nStatus Statistics:")
    print(f"New         : {summary['new']}")
    print(f"Reviewed    : {summary['reviewed']}")
    print(f"Resolved    : {summary['resolved']}")

    print("=" * 45)