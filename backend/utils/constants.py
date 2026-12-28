PROJECT_NAME = "NetSentinel AI"
PROJECT_VERSION = "1.0.0"

DETECTION_METHODS = [
    "Isolation Forest",
    "Local Outlier Factor",
    "One-Class SVM",
    "Z-Score",
    "IQR",
    "Rule-Based"
]

SEVERITY_LEVELS = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

ALERT_STATUSES = [
    "NEW",
    "UNDER_REVIEW",
    "RESOLVED",
    "FALSE_POSITIVE"
]

SUPPORTED_FILE_EXTENSIONS = [".csv"]

MAX_UPLOAD_SIZE = 5 * 1024 * 1024

MIN_RISK_SCORE = 0
MAX_RISK_SCORE = 100