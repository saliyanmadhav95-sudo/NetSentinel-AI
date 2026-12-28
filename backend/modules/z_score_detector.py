import pandas as pd
import numpy as np


# ==========================================
# NETSENTINEL AI - Z SCORE DETECTOR
# ==========================================

def detect_z_score_anomalies(
    data,
    columns=None,
    threshold=3.0
):
    """
    Detect statistical outliers using Z-Score.

    Z-Score measures how far a value is from
    the mean in standard deviation units.

    A higher absolute Z-Score indicates a
    statistically unusual value.
    """

    if not isinstance(data, pd.DataFrame):
        data = pd.DataFrame(data)

    if data.empty:
        raise ValueError("Dataset is empty.")

    if columns is None:
        columns = data.select_dtypes(
            include=[np.number]
        ).columns.tolist()

    if not columns:
        raise ValueError(
            "No numerical features available."
        )

    results = data.copy()

    z_scores = pd.DataFrame(
        index=data.index
    )

    for column in columns:

        if column not in data.columns:
            raise ValueError(
                f"Column '{column}' not found."
            )

        mean_value = data[column].mean()

        std_value = data[column].std()

        # Avoid division by zero
        if std_value == 0 or pd.isna(std_value):
            z_scores[column] = 0.0

        else:
            z_scores[column] = (
                data[column] - mean_value
            ) / std_value

    # Flag records exceeding threshold
    results["anomaly_flag"] = (
        z_scores.abs() > threshold
    ).any(axis=1)

    # Maximum abnormality score across features
    results["max_z_score"] = (
        z_scores.abs().max(axis=1)
    )

    # Identify which features were unusual
    results["anomaly_features"] = [
        [
            column
            for column in columns
            if abs(z_scores.loc[index, column])
            > threshold
        ]
        for index in data.index
    ]

    return results


# ==========================================
# SUMMARY
# ==========================================

def generate_z_score_summary(results):

    total_records = len(results)

    anomaly_count = int(
        results["anomaly_flag"].sum()
    )

    normal_count = (
        total_records - anomaly_count
    )

    percentage = (
        (anomaly_count / total_records) * 100
        if total_records > 0
        else 0
    )

    return {
        "total_records": total_records,
        "normal_records": normal_count,
        "anomaly_records": anomaly_count,
        "anomaly_percentage": round(
            percentage, 2
        )
    }


# ==========================================
# REPORT
# ==========================================

def print_z_score_report(results):

    summary = generate_z_score_summary(
        results
    )

    print("\n" + "=" * 50)

    print("NETSENTINEL AI - Z SCORE REPORT")

    print("=" * 50)

    print(
        f"Total Records    : "
        f"{summary['total_records']}"
    )

    print(
        f"Normal Records   : "
        f"{summary['normal_records']}"
    )

    print(
        f"Anomaly Records  : "
        f"{summary['anomaly_records']}"
    )

    print(
        f"Anomaly Rate     : "
        f"{summary['anomaly_percentage']}%"
    )

    print("=" * 50)

    flagged = results[
        results["anomaly_flag"]
    ]

    if not flagged.empty:

        print("\nFlagged Records:")

        print(
            flagged[
                [
                    "anomaly_flag",
                    "max_z_score",
                    "anomaly_features"
                ]
            ].to_string()
        )

    else:

        print("\nNo statistical anomalies detected.")
        