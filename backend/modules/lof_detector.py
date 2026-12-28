
"""
NetSentinel AI
Local Outlier Factor (LOF) Anomaly Detection Module

Detects unusual observations based on local neighbourhood density.
"""

import pandas as pd
from sklearn.neighbors import LocalOutlierFactor


def detect_lof_anomalies(
    data,
    contamination=0.05,
    n_neighbors=20
):
    """
    Detect anomalies using Local Outlier Factor.

    Parameters
    ----------
    data : pandas DataFrame
        Numerical feature dataset.

    contamination : float
        Expected proportion of anomalies.

    n_neighbors : int
        Number of neighbours considered.

    Returns
    -------
    pandas DataFrame
        Original data with LOF predictions and anomaly scores.
    """

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if data.empty:
        raise ValueError("Dataset is empty.")

    # Select numerical features only
    numeric_data = data.select_dtypes(include="number").copy()

    if numeric_data.empty:
        raise ValueError("No numerical features found.")

    # Remove infinite values
    numeric_data = numeric_data.replace(
        [float("inf"), float("-inf")],
        float("nan")
    )

    # Handle missing values
    numeric_data = numeric_data.fillna(
        numeric_data.median()
    )

    if len(numeric_data) < 3:
        raise ValueError(
            "LOF requires at least 3 observations."
        )

    # Adjust neighbours based on dataset size
    effective_neighbors = min(
        n_neighbors,
        len(numeric_data) - 1
    )

    # Train and detect anomalies
    model = LocalOutlierFactor(
        n_neighbors=effective_neighbors,
        contamination=contamination
    )

    predictions = model.fit_predict(numeric_data)

    # Higher score = more unusual
    anomaly_scores = -model.negative_outlier_factor_

    results = data.copy()

    results["lof_prediction"] = predictions

    results["lof_anomaly_score"] = anomaly_scores

    results["lof_status"] = results[
        "lof_prediction"
    ].map({
        1: "Normal",
        -1: "Potential Anomaly"
    })

    return results


if __name__ == "__main__":

    sample_data = pd.DataFrame({
        "login_hour": [9, 10, 11, 12, 13, 3],
        "session_duration_min": [30, 40, 35, 45, 32, 10],
        "data_usage_mb": [100, 120, 110, 130, 105, 2500],
        "failed_auth_count": [0, 0, 1, 0, 0, 8]
    })

    results = detect_lof_anomalies(
        sample_data,
        contamination=0.15,
        n_neighbors=3
    )

    print("\nLOF DETECTION RESULTS")
    print("=" * 50)

    print(
        results[
            [
                "lof_prediction",
                "lof_anomaly_score",
                "lof_status"
            ]
        ]
    )
    if __name__ == "__main__":
     print("\nLOF MODULE EXECUTED SUCCESSFULLY!") 

    
