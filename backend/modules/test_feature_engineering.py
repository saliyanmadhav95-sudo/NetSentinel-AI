import pandas as pd

from backend.modules.feature_engineering import engineer_network_features


def test_feature_engineering():

    sample_data = pd.DataFrame({
        "login_hour": [10, 3, 14],
        "session_duration_min": [30, 15, 200],
        "data_usage_mb": [100, 50, 2500],
        "failed_auth_count": [0, 1, 8]
    })

    result = engineer_network_features(sample_data)

    print("\nOriginal Dataset:")
    print(sample_data)

    print("\nEngineered Dataset:")
    print(result)

    assert "is_night_login" in result.columns
    assert "multiple_failed_attempts" in result.columns
    assert "high_data_usage" in result.columns
    assert "long_session" in result.columns

    assert result.loc[1, "is_night_login"] == 1
    assert result.loc[2, "multiple_failed_attempts"] == 1

    print("\nALL FEATURE ENGINEERING TESTS PASSED!")


if __name__ == "__main__":
    test_feature_engineering()