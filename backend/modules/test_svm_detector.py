import pandas as pd

from backend.modules.svm_detector import run_svm_detection


def test_svm_detector():

    sample_data = pd.DataFrame({
        "login_hour": [9, 10, 11, 12, 13, 14, 3],
        "session_duration_min": [30, 40, 35, 50, 25, 45, 200],
        "data_usage_mb": [100, 120, 150, 180, 90, 130, 2500],
        "failed_auth_count": [0, 0, 1, 0, 0, 1, 8]
    })

    model, results = run_svm_detection(sample_data)

    print(results)

    assert "svm_prediction" in results.columns

    assert "svm_score" in results.columns

    assert "svm_status" in results.columns

    assert len(results) == len(sample_data)

    print("\nONE-CLASS SVM TEST PASSED!")


if __name__ == "__main__":
    test_svm_detector()