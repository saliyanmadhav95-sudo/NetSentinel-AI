
"""
NetSentinel AI - Detection Service

Bridge between Detection API, event analysis and the frontend.
This is a baseline integration layer; ML detector integration
will be added using the project's existing detector modules.
"""

from datetime import datetime
from typing import Any, Dict, List
import uuid


# Temporary in-memory history.
# Later we will connect this to the existing SQLite repository.
_detection_history = []


def _assess_event(event: Dict[str, Any]) -> Dict[str, Any]:

    if not isinstance(event, dict):
        raise ValueError("Event must be a JSON object.")

    indicators = []
    risk_score = 0

    # Basic field normalization
    normalized = {
        str(key).strip().lower().replace(" ", "_"): value
        for key, value in event.items()
    }

    # Failed authentication activity
    failed_logins = normalized.get(
        "failed_logins",
        normalized.get("failed_attempts", 0)
    )

    try:
        failed_logins = int(failed_logins or 0)
    except (ValueError, TypeError):
        failed_logins = 0

    if failed_logins >= 5:
        indicators.append("Elevated failed authentication activity")
        risk_score += 30

    elif failed_logins >= 3:
        indicators.append("Multiple failed authentication attempts")
        risk_score += 15

    # Network traffic volume
    traffic = normalized.get(
        "bytes_transferred",
        normalized.get("data_volume", 0)
    )

    try:
        traffic = float(traffic or 0)
    except (ValueError, TypeError):
        traffic = 0

    if traffic > 100_000_000:
        indicators.append("High data transfer volume")
        risk_score += 25

    # Session duration
    duration = normalized.get(
        "session_duration",
        normalized.get("duration", 0)
    )

    try:
        duration = float(duration or 0)
    except (ValueError, TypeError):
        duration = 0

    if duration > 3600:
        indicators.append("Long session duration")
        risk_score += 10

    # Night-time activity flag, if supplied
    night_activity = normalized.get("is_night_activity", False)

    if str(night_activity).lower() in ("true", "1", "yes"):
        indicators.append("Activity flagged as outside normal hours")
        risk_score += 15

    risk_score = min(risk_score, 100)

    if risk_score >= 70:
        risk_level = "HIGH"

    elif risk_score >= 40:
        risk_level = "MEDIUM"

    elif risk_score >= 15:
        risk_level = "LOW"

    else:
        risk_level = "NORMAL"

    is_anomaly = risk_score >= 40

    result = {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.now().isoformat(),
        "status": "completed",
        "prediction": "ANOMALY" if is_anomaly else "NORMAL",
        "is_anomaly": is_anomaly,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "indicators": indicators,
        "explanation": (
            "Potentially unusual activity detected based on "
            "the indicators evaluated."
            if is_anomaly
            else "No significant indicators were detected "
            "by the baseline assessment."
        ),
        "model_used": "Baseline Rule Assessment",
        "input_event": normalized,
        "detectors": {
            "baseline_rules": {
                "status": "completed",
                "risk_score": risk_score,
                "indicators": indicators
            }
        }
    }

    return result


def analyze_single_event(event: Dict[str, Any]) -> Dict[str, Any]:

    result = _assess_event(event)

    _detection_history.append(result)

    return result


def analyze_batch_events(events: List[Dict[str, Any]]) -> Dict[str, Any]:

    if not isinstance(events, list):
        raise ValueError("Events must be provided as a list.")

    results = [
        analyze_single_event(event)
        for event in events
    ]

    anomaly_count = sum(
        1 for result in results
        if result["is_anomaly"]
    )

    return {
        "status": "completed",
        "total_events": len(results),
        "anomalies_detected": anomaly_count,
        "normal_events": len(results) - anomaly_count,
        "results": results
    }


def analyze_uploaded_dataset(dataset_id: str) -> Dict[str, Any]:

    try:
        from backend.services.dataset_service import load_dataset

        dataset = load_dataset(dataset_id)

    except Exception as error:
        raise ValueError(
            f"Unable to load dataset: {str(error)}"
        )

    # Convert DataFrame rows into event dictionaries
    if hasattr(dataset, "to_dict"):
        events = dataset.to_dict(orient="records")

    else:
        raise ValueError(
            "Dataset format is not supported for analysis."
        )

    return analyze_batch_events(events)


def get_detection_history(limit: int = 100) -> Dict[str, Any]:

    limit = max(1, min(int(limit), 1000))

    records = list(reversed(_detection_history[-limit:]))

    return {
        "status": "success",
        "total": len(_detection_history),
        "returned": len(records),
        "history": records
    }
