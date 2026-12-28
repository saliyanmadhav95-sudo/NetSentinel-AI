from backend.database.connection import get_connection


# ==========================================
# DETECTION RECORDS
# ==========================================

def save_detection(
    event_id,
    anomaly_detected,
    risk_score,
    severity,
    detection_method,
    explanation,
    created_at
):

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO detections (
                event_id,
                anomaly_detected,
                risk_score,
                severity,
                detection_method,
                explanation,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            event_id,
            int(bool(anomaly_detected)),
            risk_score,
            severity,
            detection_method,
            explanation,
            created_at
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_detection_history(limit=100):

    limit = max(1, min(int(limit), 1000))

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM detections
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


# ==========================================
# ALERTS
# ==========================================

def save_alert(
    detection_id,
    severity,
    title,
    description,
    created_at
):

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO alerts (
                detection_id,
                severity,
                title,
                description,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            detection_id,
            severity,
            title,
            description,
            created_at
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_alerts(limit=100):

    limit = max(1, min(int(limit), 1000))

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM alerts
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def update_alert_status(alert_id, status):

    allowed_statuses = {
        "NEW",
        "UNDER_REVIEW",
        "RESOLVED",
        "FALSE_POSITIVE"
    }

    if status not in allowed_statuses:
        return False

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE alerts
            SET status = ?
            WHERE id = ?
        """, (status, alert_id))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()