import pandas as pd

from backend.modules.z_score_detector import (
    detect_z_score_anomalies,
    generate_z_score_summary,
    print_z_score_report
)


# ==========================================
# SAMPLE DATA
# ==========================================

sample_data = pd.DataFrame({
    "login_hour": [
        9, 10, 11, 12, 13, 14, 15, 16, 10, 3
    ],

    "session_duration_min": [
        30, 40, 35, 50, 45, 30, 60, 40, 35, 500
    ],

    "data_usage_mb": [
        100, 150, 200, 120, 180, 250, 100, 130, 160, 10000
    ],

    "failed_auth_count": [
        0, 0, 1, 0, 0, 1, 0, 0, 0, 15
    ]
})


# ==========================================
# RUN DETECTOR
# ==========================================

results = detect_z_score_anomalies(
    sample_data,
    threshold=3.0
)


# ==========================================
# TEST RESULTS
# ==========================================

assert "anomaly_flag" in results.columns

assert "max_z_score" in results.columns

assert "anomaly_features" in results.columns

assert len(results) == len(sample_data)


# Check that the deliberately unusual
# final sample is detected.
assert bool(results.iloc[-1]["anomaly_flag"]) is True


# ==========================================
# SUMMARY TEST
# ==========================================

summary = generate_z_score_summary(results)

assert summary["total_records"] == 10

assert summary["anomaly_records"] >= 1

assert summary["normal_records"] >= 1


# ==========================================
# DISPLAY
# ==========================================

print_z_score_report(results)


print("\nALL Z-SCORE TESTS PASSED!")