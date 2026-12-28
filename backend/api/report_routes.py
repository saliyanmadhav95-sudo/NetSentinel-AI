from fastapi import APIRouter

from backend.services.report_service import (
    generate_detection_summary,
    generate_alert_summary,
    generate_system_report
)

router = APIRouter()


@router.get("/summary")
def get_summary():

    return {
        "status": "success",
        "data": generate_system_report()
    }


@router.get("/detections")
def detection_report():

    return {
        "status": "success",
        "report": generate_detection_summary()
    }


@router.get("/alerts")
def alerts_report():

    return {
        "status": "success",
        "report": generate_alert_summary()
    }