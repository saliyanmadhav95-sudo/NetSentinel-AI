from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class TrainingRequest(BaseModel):
    dataset_id: str


@router.get("/")
def training_status():

    return {
        "module": "NetSentinel AI ML Training",
        "status": "ready",
        "algorithms": [
            "Isolation Forest",
            "Local Outlier Factor",
            "One-Class SVM"
        ]
    }


@router.post("/train")
def train_dataset(request: TrainingRequest):

    try:

        from backend.services.training_service import train_models

        result = train_models(request.dataset_id)

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )