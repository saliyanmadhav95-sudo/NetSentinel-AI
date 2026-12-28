from backend.api.training_routes import router as training_router
from backend.api.detection_routes import router as detection_router
from fastapi import APIRouter

from backend.api.dataset_routes import router as dataset_router
from backend.api.alert_routes import router as alert_router
from backend.api.report_routes import router as report_router

router = APIRouter()


@router.get("/")
def api_home():

    return {
        "project": "NetSentinel AI",
        "message": "NetSentinel API is working",
        "status": "active"
    }


@router.get("/health")
def api_health():

    return {
        "status": "healthy",
        "service": "NetSentinel API"
    }
router.include_router(
    training_router,
    prefix="/training",
    tags=["ML Training"]
)


# ==========================================
# DATASET API
# ==========================================

router.include_router(
    dataset_router,
    prefix="/datasets",
    tags=["Datasets"]
)


# ==========================================
# ALERT API
# ==========================================

router.include_router(
    alert_router,
    prefix="/alerts",
    tags=["Alerts"]
)


# ==========================================
# REPORT API
# ==========================================

router.include_router(
    report_router,
    prefix="/reports",
    tags=["Reports"]
)
router.include_router(
    detection_router,
    prefix="/detection",
    tags=["Detection"]
)