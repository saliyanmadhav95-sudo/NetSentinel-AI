from fastapi import APIRouter, HTTPException, Query

from backend.services.alert_service import (
    fetch_alerts,
    change_alert_status,
    get_alert_summary
)

router = APIRouter()


@router.get("/")
def list_alerts(limit: int = Query(100, ge=1, le=1000)):

    return {
        "status": "success",
        "total": len(fetch_alerts(limit)),
        "alerts": fetch_alerts(limit)
    }


@router.get("/summary")
def alert_summary():

    return {
        "status": "success",
        "summary": get_alert_summary()
    }


@router.put("/{alert_id}/status")
def update_alert(
    alert_id: int,
    status: str
):

    allowed_statuses = [
        "NEW",
        "UNDER_REVIEW",
        "RESOLVED",
        "FALSE_POSITIVE"
    ]

    status = status.upper()

    if status not in allowed_statuses:

        raise HTTPException(
            status_code=400,
            detail="Invalid alert status."
        )

    updated = change_alert_status(
        alert_id,
        status
    )

    if not updated:

        raise HTTPException(
            status_code=404,
            detail="Alert not found."
        )

    return {
        "status": "success",
        "message": "Alert status updated.",
        "alert_id": alert_id,
        "new_status": status
    }