import pandas as pd


def preprocess_network_dataset(data):

    # Create a copy of the dataset
    cleaned_data = data.copy()

    # Standardize column names
    cleaned_data.columns = (
        cleaned_data.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Remove duplicate records
    cleaned_data = cleaned_data.drop_duplicates()

    # Replace infinite values
    cleaned_data = cleaned_data.replace(
        [float("inf"), float("-inf")],
        pd.NA
    )

    # Handle missing numerical values
    numeric_columns = cleaned_data.select_dtypes(
        include=["number"]
    ).columns

    for column in numeric_columns:

        median_value = cleaned_data[column].median()

        cleaned_data[column] = cleaned_data[column].fillna(
            median_value
        )

    # Handle missing text values
    text_columns = cleaned_data.select_dtypes(
        include=["object", "string"]
    ).columns

    for column in text_columns:

        cleaned_data[column] = cleaned_data[column].fillna(
            "Unknown"
        )

    return cleaned_data