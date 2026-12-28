from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_DIR = PROJECT_ROOT / "datasets"
RAW_DATA_DIR = DATASET_DIR / "raw"
PROCESSED_DATA_DIR = DATASET_DIR / "processed"
TEST_DATA_DIR = DATASET_DIR / "test_data"
UPLOAD_DATA_DIR = DATASET_DIR / "uploads"
METADATA_DIR = DATASET_DIR / "metadata"

MODEL_DIR = PROJECT_ROOT / "models"
TRAINED_MODEL_DIR = MODEL_DIR / "trained"
MODEL_RESULTS_DIR = MODEL_DIR / "results"

DATABASE_PATH = PROJECT_ROOT / "netsentinel.db"

MAX_UPLOAD_SIZE = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = [".csv"]

REQUIRED_DIRECTORIES = [
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    TEST_DATA_DIR,
    UPLOAD_DATA_DIR,
    METADATA_DIR,
    MODEL_DIR,
    TRAINED_MODEL_DIR,
    MODEL_RESULTS_DIR
]

for directory in REQUIRED_DIRECTORIES:
    directory.mkdir(parents=True, exist_ok=True)