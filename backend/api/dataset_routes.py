
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import pandas as pd
import io
import uuid
import json
from datetime import datetime

from backend.modules.dataset_analyzer import DatasetAnalyzer

router = APIRouter()

# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

UPLOAD_DIR = PROJECT_ROOT / "datasets" / "uploads"
METADATA_DIR = PROJECT_ROOT / "datasets" / "metadata"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
METADATA_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 5 * 1024 * 1024


# ==========================================
# HELPER: LOAD METADATA
# ==========================================

def load_metadata(dataset_id: str):

    metadata_path = METADATA_DIR / f"{dataset_id}.json"

    if not metadata_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Dataset not found."
        )

    try:
        with open(metadata_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to read dataset metadata."
        )


# ==========================================
# HELPER: SAVE METADATA
# ==========================================

def save_metadata(dataset_id: str, metadata: dict):

    metadata_path = METADATA_DIR / f"{dataset_id}.json"

    try:
        with open(metadata_path, "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to save dataset metadata."
        )


# ==========================================
# DATASET UPLOAD
# ==========================================

@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file was selected."
        )

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed."
        )

    file_content = await file.read(MAX_FILE_SIZE + 1)

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File is too large. Maximum size is 5 MB."
        )

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    try:
        dataframe = pd.read_csv(io.BytesIO(file_content))

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid CSV file."
        )

    if len(dataframe.columns) == 0:
        raise HTTPException(
            status_code=400,
            detail="Dataset contains no columns."
        )

    if dataframe.empty:
        raise HTTPException(
            status_code=400,
            detail="Dataset contains no records."
        )

    dataset_id = uuid.uuid4().hex
    stored_filename = f"{dataset_id}.csv"

    file_path = UPLOAD_DIR / stored_filename

    try:
        file_path.write_bytes(file_content)

    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Unable to save dataset."
        )

    metadata = {
        "dataset_id": dataset_id,
        "original_filename": file.filename,
        "stored_filename": stored_filename,
        "rows": int(len(dataframe)),
        "columns": int(len(dataframe.columns)),
        "column_names": dataframe.columns.tolist(),
        "file_size_bytes": int(len(file_content)),
        "upload_timestamp": datetime.now().isoformat(),
        "status": "uploaded",
        "analysis_status": "pending",
        "training_status": "not_started"
    }

    save_metadata(dataset_id, metadata)

    return {
        "status": "success",
        "message": "Dataset uploaded successfully.",
        "dataset_id": dataset_id,
        "original_filename": file.filename,
        "stored_filename": stored_filename,
        "rows": int(len(dataframe)),
        "columns": int(len(dataframe.columns)),
        "column_names": dataframe.columns.tolist(),
        "file_size_bytes": int(len(file_content)),
        "upload_timestamp": metadata["upload_timestamp"],
        "analysis_status": "pending"
    }


# ==========================================
# LIST DATASETS
# ==========================================

@router.get("/list")
def list_datasets():

    datasets = []

    for metadata_file in METADATA_DIR.glob("*.json"):

        try:
            with open(metadata_file, "r", encoding="utf-8") as file:
                metadata = json.load(file)

            datasets.append(metadata)

        except Exception:
            continue

    return {
        "status": "success",
        "total_datasets": len(datasets),
        "datasets": datasets
    }


# ==========================================
# ANALYZE DATASET
# ==========================================

@router.post("/{dataset_id}/analyze")
def analyze_dataset(dataset_id: str):

    # 1. Get dataset metadata
    metadata = load_metadata(dataset_id)

    # 2. Find uploaded dataset
    dataset_path = UPLOAD_DIR / metadata["stored_filename"]

    if not dataset_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Uploaded dataset file not found."
        )

    # 3. Load CSV
    try:
        dataframe = pd.read_csv(dataset_path)

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read uploaded dataset."
        )

    # 4. Update status
    metadata["analysis_status"] = "processing"

    save_metadata(dataset_id, metadata)

    # 5. Run dataset analyzer
    try:

        analyzer = DatasetAnalyzer(dataframe)

        analysis_results = analyzer.analyze()

    except Exception as error:

        metadata["analysis_status"] = "failed"

        save_metadata(dataset_id, metadata)

        raise HTTPException(
            status_code=500,
            detail=f"Dataset analysis failed: {str(error)}"
        )

    # 6. Update metadata
    metadata["analysis_status"] = "completed"

    metadata["analysis_timestamp"] = datetime.now().isoformat()

    metadata["quality_score"] = analysis_results["quality_score"]["score"]

    metadata["suitability"] = analysis_results["suitability"]["status"]

    save_metadata(dataset_id, metadata)

    # 7. Return results
    return {
        "status": "success",
        "message": "Dataset analysis completed successfully.",
        "dataset_id": dataset_id,
        "dataset_name": metadata["original_filename"],
        "analysis_timestamp": metadata["analysis_timestamp"],
        "analysis_results": analysis_results
    }


# ==========================================
# GET DATASET INFORMATION
# ==========================================

@router.get("/{dataset_id}")
def get_dataset_info(dataset_id: str):

    metadata = load_metadata(dataset_id)

    return {
        "status": "success",
        "dataset": metadata
    }


# ==========================================
# DELETE DATASET
# ==========================================

@router.delete("/{dataset_id}")
def delete_dataset(dataset_id: str):

    metadata = load_metadata(dataset_id)

    dataset_path = UPLOAD_DIR / metadata["stored_filename"]

    metadata_path = METADATA_DIR / f"{dataset_id}.json"

    try:

        if dataset_path.exists():
            dataset_path.unlink()

        if metadata_path.exists():
            metadata_path.unlink()

    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete dataset."
        )

    return {
        "status": "success",
        "message": "Dataset deleted successfully.",
        "dataset_id": dataset_id
    }
