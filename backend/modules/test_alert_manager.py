from backend.modules.alert_manager import (
    create_alert,
    update_alert_status,
    filter_alerts_by_severity,
    filter_alerts_by_status,
    filter_alerts_by_device,
    generate_alert_summary,
    print_alert_report,
    print_alert_summary
)


# ==========================================
# SAMPLE EVENTS
# ==========================================

event_1 = {
    "event_id": 101,
    "device_id": "DEVICE_001",
    "login_hour": 2,
    "session_duration_min": 200,
    "data_usage_mb": 2500,
    "failed_auth_count": 8
}

risk_1 = {
    "risk_score": 100,
    "risk_level": "CRITICAL",
    "reasons": [
        "Unusual login time",
        "High number of failed authentication attempts",
        "Very high data usage",
        "Unusually long session"
    ]
}


event_2 = {
    "event_id": 102,
    "device_id": "DEVICE_002",
    "login_hour": 10,
    "session_duration_min": 45,
    "data_usage_mb": 150,
    "failed_auth_count": 0
}

risk_2 = {
    "risk_score": 15,
    "risk_level": "LOW",
    "reasons": [
        "Minor unusual indicator detected"
    ]
}


event_3 = {
    "event_id": 103,
    "device_id": "DEVICE_003",
    "login_hour": 23,
    "session_duration_min": 130,
    "data_usage_mb": 1200,
    "failed_auth_count": 3
}

risk_3 = {
    "risk_score": 70,
    "risk_level": "HIGH",
    "reasons": [
        "Unusual login time",
        "Extended session duration",
        "High data usage"
    ]
}


# ==========================================
# CREATE ALERTS
# ==========================================

alert_1 = create_alert(event_1, risk_1)
alert_2 = create_alert(event_2, risk_2)
alert_3 = create_alert(event_3, risk_3)

alerts = [alert_1, alert_2, alert_3]


# ==========================================
# TEST 1 - ALERT CREATION
# ==========================================

assert alert_1["severity"] == "CRITICAL"
assert alert_2["severity"] == "LOW"
assert alert_3["severity"] == "HIGH"

assert alert_1["status"] == "NEW"
assert alert_1["alert_id"] != alert_2["alert_id"]

print("TEST 1 PASSED: Alert creation")


# ==========================================
# TEST 2 - STATUS UPDATES
# ==========================================

update_alert_status(alert_1, "REVIEWED")
update_alert_status(alert_2, "RESOLVED")

assert alert_1["status"] == "REVIEWED"
assert alert_2["status"] == "RESOLVED"

print("TEST 2 PASSED: Status updates")


# ==========================================
# TEST 3 - SEVERITY FILTERING
# ==========================================

critical_alerts = filter_alerts_by_severity(
    alerts, "CRITICAL"
)

assert len(critical_alerts) == 1

print("TEST 3 PASSED: Severity filtering")


# ==========================================
# TEST 4 - STATUS FILTERING
# ==========================================

new_alerts = filter_alerts_by_status(
    alerts, "NEW"
)

assert len(new_alerts) == 1

print("TEST 4 PASSED: Status filtering")


# ==========================================
# TEST 5 - DEVICE FILTERING
# ==========================================

device_alerts = filter_alerts_by_device(
    alerts, "DEVICE_001"
)

assert len(device_alerts) == 1

print("TEST 5 PASSED: Device filtering")


# ==========================================
# TEST 6 - SUMMARY
# ==========================================

summary = generate_alert_summary(alerts)

assert summary["total_alerts"] == 3
assert summary["critical"] == 1
assert summary["high"] == 1
assert summary["low"] == 1
assert summary["reviewed"] == 1
assert summary["resolved"] == 1

print("TEST 6 PASSED: Alert statistics")


# ==========================================
# DISPLAY RESULTS
# ==========================================

print_alert_report(alert_1)

print_alert_summary(summary)


# ==========================================
# FINAL RESULT
# ==========================================

print("\n" + "=" * 50)
print("ALL ALERT MANAGER TESTS PASSED!")
print("=" * 50)