from pathlib import Path
import pandas as pd


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Default dataset
DEFAULT_DATASET = PROJECT_ROOT / "datasets" / "network_events.csv"


def load_dataset(file_path=None):
    """
    Loads a CSV or Parquet dataset.

    Parameters:
        file_path: Optional path to the dataset.

    Returns:
        pandas DataFrame
    """

    if file_path is None:
        file_path = DEFAULT_DATASET

    file_path = Path(file_path)

    try:

        # Check if file exists
        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        # Load CSV
        if file_path.suffix.lower() == ".csv":
            data = pd.read_csv(file_path)

        # Load Parquet
        elif file_path.suffix.lower() == ".parquet":
            data = pd.read_parquet(file_path)

        else:
            raise ValueError(
                "Unsupported file format. Use CSV or Parquet."
            )

        print("\n========== DATASET LOADED ==========")
        print(f"File: {file_path.name}")
        print(f"Rows: {data.shape[0]}")
        print(f"Columns: {data.shape[1]}")

        print("\nColumn Names:")
        print(data.columns.tolist())

        print("\nFirst 5 Records:")
        print(data.head())

        print("\nDataset Information:")
        print(data.info())

        print("\n==================================")

        return data

    except Exception as error:

        print(f"\nDataset loading failed: {error}")

        return None


# Run the loader directly
if __name__ == "__main__":
    load_dataset()