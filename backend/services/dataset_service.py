from pathlib import Path
import pandas as pd

from backend.utils.config import (
    UPLOAD_DATA_DIR,
    METADATA_DIR
)


def get_dataset_path(dataset_id, stored_filename):

    # Dataset ID must be a generated UUID-like identifier.
    if not dataset_id or not stored_filename:
        raise ValueError("Invalid dataset information.")

    path = UPLOAD_DATA_DIR / stored_filename

    # Prevent paths escaping the uploads directory.
    resolved_path = path.resolve()
    upload_root = UPLOAD_DATA_DIR.resolve()

    if upload_root not in resolved_path.parents:
        raise ValueError("Invalid dataset path.")

    if not resolved_path.exists():
        raise FileNotFoundError("Dataset file not found.")

    return resolved_path


def load_dataset(dataset_id, stored_filename):

    dataset_path = get_dataset_path(
        dataset_id,
        stored_filename
    )

    return pd.read_csv(dataset_path)


def get_metadata_path(dataset_id):

    return METADATA_DIR / f"{dataset_id}.json"


def get_dataset_basic_summary(dataframe):

    numeric_columns = dataframe.select_dtypes(
        include="number"
    )

    return {
        "rows": int(len(dataframe)),
        "columns": int(len(dataframe.columns)),
        "column_names": dataframe.columns.tolist(),
        "missing_values": int(
            dataframe.isnull().sum().sum()
        ),
        "duplicate_rows": int(
            dataframe.duplicated().sum()
        ),
        "numeric_columns": numeric_columns.columns.tolist(),
        "categorical_columns": (
            dataframe.select_dtypes(
                include=["object", "category"]
            ).columns.tolist()
        )
    }