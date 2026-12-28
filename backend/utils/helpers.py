from datetime import datetime


def get_current_timestamp():
    return datetime.now().isoformat()


def safe_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def get_severity_from_score(score):

    score = safe_float(score)

    if score >= 90:
        return "CRITICAL"

    if score >= 70:
        return "HIGH"

    if score >= 40:
        return "MEDIUM"

    return "LOW"


def create_response(status, message, data=None):

    response = {
        "status": status,
        "message": message,
        "timestamp": get_current_timestamp()
    }

    if data is not None:
        response["data"] = data

    return response