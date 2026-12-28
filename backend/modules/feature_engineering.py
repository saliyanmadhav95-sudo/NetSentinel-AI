import pandas as pd


def engineer_network_features(data):

    # Create a copy so the original dataset remains unchanged
    features = data.copy()

    # Convert login hour into a numerical feature
    if "login_hour" in features.columns:
        features["login_hour"] = pd.to_numeric(
            features["login_hour"],
            errors="coerce"
        )

    # Convert numerical columns safely
    numerical_columns = [
        "session_duration_min",
        "data_usage_mb",
        "failed_auth_count"
    ]

    for column in numerical_columns:

        if column in features.columns:
            features[column] = pd.to_numeric(
                features[column],
                errors="coerce"
            )

    # Create a feature indicating unusual login timing
    if "login_hour" in features.columns:

        features["is_night_login"] = (
            (features["login_hour"] >= 0) &
            (features["login_hour"] <= 5)
        ).astype(int)

    # Create a feature indicating repeated failed authentication
    if "failed_auth_count" in features.columns:

        features["multiple_failed_attempts"] = (
            features["failed_auth_count"] >= 3
        ).astype(int)

    # Create a feature indicating unusually high data usage
    if "data_usage_mb" in features.columns:

        median_usage = features["data_usage_mb"].median()

        features["high_data_usage"] = (
            features["data_usage_mb"] > median_usage * 2
        ).astype(int)

    # Create a feature indicating a long session
    if "session_duration_min" in features.columns:

        median_duration = features["session_duration_min"].median()

        features["long_session"] = (
            features["session_duration_min"] > median_duration * 2
        ).astype(int)
    features["long_session"] = (
        features["session_duration_min"] > median_duration * 2
    ).astype(int)

    # Return the engineered features
    return features


# Backward-compatible function name for existing modules/tests
def extract_features(data):
    return engineer_network_features(data)
    return engineer_network_features(data)

    return features