from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Any

router = APIRouter()


class EventRequest(BaseModel):
    event: Dict[str, Any]


class BatchRequest(BaseModel):
    events: List[Dict[str, Any]]


class DatasetRequest(BaseModel):
    dataset_id: str


@router.get("/")
def detection_home():
    return {
        "module": "NetSentinel AI Detection",
        "status": "active"
    }


@router.get("/status")
def detection_status():
    return {
        "status": "ready",
        "message": "Detection API is operational"
    }


@router.post("/analyze-event")
def analyze_event(request: EventRequest):
    try:
        from backend.services.detection_service import analyze_single_event

        return analyze_single_event(request.event)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-batch")
def analyze_batch(request: BatchRequest):
    try:
        from backend.services.detection_service import analyze_batch_events

        return analyze_batch_events(request.events)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-dataset")
def analyze_dataset(request: DatasetRequest):
    try:
        from backend.services.detection_service import analyze_uploaded_dataset

        return analyze_uploaded_dataset(request.dataset_id)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history")
def detection_history(limit: int = 100):
    try:
        from backend.services.detection_service import get_detection_history

        return get_detection_history(limit)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))