import pandas as pd

from backend.modules.data_validator import (
    validate_dataset,
    print_validation_report
)


def test_validator():

    print("\nTEST 1: CLEAN DATASET")

    clean_data = pd.DataFrame({
        "login_hour": [9, 10, 11, 12],
        "data_usage_mb": [100, 150, 200, 250],
        "session_duration_min": [30, 40, 50, 60]
    })

    report = validate_dataset(clean_data)

    print_validation_report(report)

    print("\nTEST 2: DATASET WITH MISSING VALUES")

    dirty_data = pd.DataFrame({
        "login_hour": [9, 10, None, 12],
        "data_usage_mb": [100, 150, 200, 250],
        "session_duration_min": [30, 40, 50, 60]
    })

    report = validate_dataset(dirty_data)

    print_validation_report(report)

    print("\nTEST 3: DATASET WITH DUPLICATES")

    duplicate_data = pd.DataFrame({
        "login_hour": [9, 10, 10, 12],
        "data_usage_mb": [100, 150, 150, 250],
        "session_duration_min": [30, 40, 40, 60]
    })

    report = validate_dataset(duplicate_data)

    print_validation_report(report)


if __name__ == "__main__":
    test_validator()