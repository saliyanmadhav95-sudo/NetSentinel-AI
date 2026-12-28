import pandas as pd

from backend.modules.iqr_detector import (
    detect_iqr_anomalies,
    print_iqr_report
)


def test_iqr_detector():

    data = pd.DataFrame({
        "login_hour": [9, 10, 11, 12, 13, 14, 15, 2],
        "data_usage_mb": [100, 120, 150, 180, 200, 220, 250, 5000],
        "session_duration_min": [30, 40, 45, 50, 55, 60, 65, 300]
    })

    results = detect_iqr_anomalies(data)

    print("\nIQR RESULTS:")
    print(results)

    print_iqr_report(results)

    assert "iqr_anomaly" in results.columns
    assert results["iqr_anomaly"].dtype == bool
    assert results["iqr_anomaly"].sum() >= 1

    print("\nALL IQR TESTS PASSED!")


if __name__ == "__main__":
    test_iqr_detector()