
"""
NetSentinel AI
Isolation Forest Anomaly Detection Module

This module trains an Isolation Forest model and
detects unusual observations in numerical network data.
"""

import numpy as np


def train_isolation_forest(
    data,
    contamination=0.05,
    random_state=42
):
    """
    Train an Isolation Forest model.

    Parameters
    ----------
    data : pandas DataFrame
        Numerical feature dataset.

    contamination : float
        Estimated proportion of unusual observations.

    random_state : int
        Ensures reproducible experiments.

    Returns
    -------
    model : trained Isolation Forest model
    """

    if data is None or data.empty:
        raise ValueError("Training data is empty.")

    if not 0 < contamination <= 0.5:
        raise ValueError(
            "Contamination must be between 0 and 0.5."
        )

    # Import inside the function so other modules
    # can still be imported if ML dependencies fail.
    try:
        from sklearn.ensemble import IsolationForest
    except ImportError as error:
        raise ImportError(
            "Scikit-learn could not be imported. "
            "Check the Python environment."
        ) from error

    model = IsolationForest(
        n_estimators=200,
        contamination=contamination,
        random_state=random_state,
        n_jobs=1
    )

    model.fit(data)

    return model


def detect_anomalies(model, data):
    """
    Predict normal and unusual observations.

    Isolation Forest output:
        1  = normal
       -1  = anomaly
    """

    if model is None:
        raise ValueError("Model has not been trained.")

    if data is None or data.empty:
        raise ValueError("Input data is empty.")

    predictions = model.predict(data)

    # Lower decision scores indicate more unusual records.
    decision_scores = model.decision_function(data)

    # Convert scores so higher values indicate
    # greater anomaly tendency.
    anomaly_scores = -decision_scores

    results = data.copy()

    results["prediction"] = predictions

    results["status"] = np.where(
        predictions == -1,
        "Anomaly",
        "Normal"
    )

    results["anomaly_score"] = anomaly_scores

    return results


def get_detection_summary(results):
    """
    Generate summary statistics from detection results.
    """

    if results is None or results.empty:
        raise ValueError("Detection results are empty.")

    total_records = len(results)

    anomaly_count = int(
        (results["prediction"] == -1).sum()
    )

    normal_count = int(
        (results["prediction"] == 1).sum()
    )

    anomaly_percentage = (
        anomaly_count / total_records
    ) * 100

    return {
        "total_records": total_records,
        "normal_records": normal_count,
        "anomaly_records": anomaly_count,
        "anomaly_percentage": round(
            anomaly_percentage, 2
        )
    }
