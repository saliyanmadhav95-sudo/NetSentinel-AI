from backend.modules.explanation_engine import (
    generate_explanation,
    print_explanation_report
)


# Sample network event
sample_event = {
    "event_id": 101,
    "device_id": "DEVICE_101",
    "login_hour": 2,
    "session_duration_min": 200,
    "data_usage_mb": 2500,
    "failed_auth_count": 8
}


# Sample result from anomaly scoring
sample_risk_result = {
    "risk_score": 100,
    "risk_level": "CRITICAL",
    "reasons": [
        "Unusual login time",
        "High number of failed authentication attempts",
        "Very high data usage",
        "Unusually long session"
    ]
}


# Simulated algorithm results for testing
sample_model_results = {
    "Isolation Forest": {
        "prediction": 1
    },
    "Z-Score": {
        "prediction": 1
    },
    "LOF": {
        "prediction": 0
    }
}


# Generate explanation
explanation = generate_explanation(
    sample_event,
    sample_risk_result,
    sample_model_results
)


# Display report
print_explanation_report(explanation)


# ----------------------------------------
# TESTS
# ----------------------------------------

assert explanation["risk_score"] == 100

assert explanation["risk_level"] == "CRITICAL"

assert len(explanation["indicators"]) == 4

assert explanation["model_agreement"]["models_checked"] == 3

assert explanation["model_agreement"]["models_flagged"] == 2

assert explanation["recommended_action"] != ""

assert explanation["summary"] != ""

assert explanation["limitation"] != ""


print("\nALL EXPLANATION ENGINE TESTS PASSED!")