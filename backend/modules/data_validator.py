import pandas as pd


def validate_dataset(df):
    """
    Validate a dataset before preprocessing and machine learning.
    """

    report = {
        "valid": True,
        "rows": len(df),
        "columns": len(df.columns),
        "issues": [],
        "missing_values": {},
        "duplicate_rows": 0
    }

    # Check whether dataset is empty
    if df.empty:
        report["valid"] = False
        report["issues"].append("Dataset is empty.")
        return report

    # Check missing values
    missing = df.isnull().sum()

    missing_columns = missing[missing > 0]

    if not missing_columns.empty:
        report["missing_values"] = missing_columns.to_dict()
        report["issues"].append(
            "Missing values detected in dataset."
        )

    # Check duplicate rows
    duplicates = df.duplicated().sum()

    report["duplicate_rows"] = int(duplicates)

    if duplicates > 0:
        report["issues"].append(
            f"{duplicates} duplicate rows detected."
        )

    # Check column names
    if len(df.columns) == 0:
        report["valid"] = False
        report["issues"].append("Dataset contains no columns.")

    # Check infinite values in numeric columns
    numeric_df = df.select_dtypes(include="number")

    if not numeric_df.empty:
        infinite_values = numeric_df.isin(
            [float("inf"), float("-inf")]
        ).sum().sum()

        if infinite_values > 0:
            report["issues"].append(
                "Infinite numeric values detected."
            )

    # Final status
    if report["issues"]:
        report["valid"] = False

    return report


def print_validation_report(report):

    print("\n" + "=" * 50)
    print("       DATASET VALIDATION REPORT")
    print("=" * 50)

    print(f"Dataset Rows: {report['rows']}")
    print(f"Dataset Columns: {report['columns']}")
    print(f"Duplicate Rows: {report['duplicate_rows']}")

    print("\nMissing Values:")

    if report["missing_values"]:
        for column, count in report["missing_values"].items():
            print(f"- {column}: {count}")
    else:
        print("No missing values detected.")

    print("\nIssues:")

    if report["issues"]:
        for issue in report["issues"]:
            print(f"- {issue}")
    else:
        print("No issues detected.")

    print("\nDataset Status:")

    if report["valid"]:
        print("DATASET PASSED VALIDATION")
    else:
        print("DATASET NEEDS CLEANING")

    print("=" * 50)