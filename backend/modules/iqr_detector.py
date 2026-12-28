
import pandas as pd


def detect_iqr_anomalies(data, columns=None, multiplier=1.5):

    """
    Detect unusual values using the Interquartile Range (IQR).

    Returns:
        A DataFrame containing anomaly flags and detected reasons.
    """

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame")

    if data.empty:
        raise ValueError("Dataset cannot be empty")

    if columns is None:
        columns = data.select_dtypes(include="number").columns.tolist()

    if not columns:
        raise ValueError("No numeric columns available for IQR detection")

    results = data.copy()

    anomaly_flags = []
    anomaly_reasons = []

    for index, row in data.iterrows():

        row_reasons = []

        for column in columns:

            if column not in data.columns:
                continue

            q1 = data[column].quantile(0.25)
            q3 = data[column].quantile(0.75)

            iqr = q3 - q1

            lower_bound = q1 - multiplier * iqr
            upper_bound = q3 + multiplier * iqr

            value = row[column]

            if value < lower_bound or value > upper_bound:

                row_reasons.append(
                    f"{column} outside normal statistical range"
                )

        anomaly_flags.append(len(row_reasons) > 0)
        anomaly_reasons.append(row_reasons)

    results["iqr_anomaly"] = anomaly_flags
    results["iqr_reasons"] = anomaly_reasons

    results["iqr_anomaly"] = results["iqr_anomaly"].astype(bool)

    return results


def print_iqr_report(results):

    print("\n" + "=" * 50)
    print("NETSENTINEL AI - IQR DETECTION REPORT")
    print("=" * 50)

    total_records = len(results)

    anomaly_count = results["iqr_anomaly"].sum()

    normal_count = total_records - anomaly_count

    percentage = (
        anomaly_count / total_records * 100
        if total_records > 0
        else 0
    )

    print(f"Total Records: {total_records}")
    print(f"Normal Records: {normal_count}")
    print(f"Anomaly Records: {anomaly_count}")
    print(f"Anomaly Percentage: {percentage:.2f}%")

    print("\nDetected Indicators:")

    for index, row in results.iterrows():

        if row["iqr_anomaly"]:

            print(f"\nRecord {index}:")
            
            for reason in row["iqr_reasons"]:
                print(f"- {reason}")

    print("=" * 50)
