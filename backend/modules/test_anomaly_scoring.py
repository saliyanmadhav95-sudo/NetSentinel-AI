from backend.modules.anomaly_scoring import (
    calculate_risk_score,
    print_risk_report
)


# Sample event 1: Normal activity
normal_event = {
    "login_hour": 10,
    "failed_auth_count": 0,
    "data_usage_mb": 150,
    "session_duration_min": 45
}


# Sample event 2: Unusual activity indicators
unusual_event = {
    "login_hour": 2,
    "failed_auth_count": 6,
    "data_usage_mb": 2500,
    "session_duration_min": 200
}


# Test normal event
normal_result = calculate_risk_score(normal_event)

print("\nNORMAL EVENT TEST")
print_risk_report(normal_result)


# Test unusual event
unusual_result = calculate_risk_score(unusual_event)

print("\nUNUSUAL EVENT TEST")
print_risk_report(unusual_result)


# Basic assertions
assert normal_result["risk_level"] == "LOW"
assert unusual_result["risk_level"] == "CRITICAL"
assert unusual_result["risk_score"] <= 100

print("\nALL RISK SCORING TESTS PASSED!")