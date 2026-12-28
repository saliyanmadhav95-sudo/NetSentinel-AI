from backend.database.connection import get_connection


def create_tables():

    connection = get_connection()

    try:

        cursor = connection.cursor()

        # Dataset information
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS datasets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dataset_id TEXT UNIQUE NOT NULL,
                filename TEXT NOT NULL,
                rows_count INTEGER DEFAULT 0,
                columns_count INTEGER DEFAULT 0,
                upload_timestamp TEXT,
                analysis_status TEXT DEFAULT 'pending',
                training_status TEXT DEFAULT 'not_started'
            )
        """)

        # Network events
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS network_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id TEXT,
                device_id TEXT,
                event_timestamp TEXT,
                login_hour INTEGER,
                session_duration REAL,
                data_usage REAL,
                failed_auth_count INTEGER,
                created_at TEXT
            )
        """)

        # Detection results
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS detections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id TEXT,
                anomaly_detected INTEGER,
                risk_score REAL,
                severity TEXT,
                detection_method TEXT,
                explanation TEXT,
                created_at TEXT
            )
        """)

        # Alerts
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                detection_id INTEGER,
                severity TEXT,
                title TEXT,
                description TEXT,
                status TEXT DEFAULT 'NEW',
                created_at TEXT,
                FOREIGN KEY (detection_id)
                    REFERENCES detections(id)
                    ON DELETE SET NULL
            )
        """)

        # Model evaluation records
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS model_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                model_name TEXT NOT NULL,
                dataset_name TEXT,
                precision_score REAL,
                recall_score REAL,
                f1_score REAL,
                accuracy REAL,
                false_positive_rate REAL,
                processing_time REAL,
                training_timestamp TEXT
            )
        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    create_tables()
    print("NetSentinel database tables initialized.")