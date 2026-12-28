
import pandas as pd

from backend.modules.feature_engineering import extract_features

from backend.modules.isolation_forest import (
    train_isolation_forest,
    detect_anomalies,
    get_detection_summary
)


# Sample data created only for testing our project
sample_data = pd.DataFrame({
    "event_id": range(1, 21),
    "login_hour": [
        9, 10, 11, 12, 13, 14, 15, 16, 9, 10,
        11, 13, 14, 15, 16, 2, 3, 23, 1, 22
    ],
    "session_duration_min": [
        35, 45, 30, 60, 25, 50, 40, 30, 55, 20,
        45, 35, 65, 25, 40, 15, 10, 180, 5, 120
    ],
    "data_usage_mb": [
        120, 200, 85, 350, 90, 180, 150, 100, 250, 70,
        170, 130, 400, 90, 160, 30, 20, 2500, 15, 1800
    ],
    "failed_auth_count": [
        0, 0, 1, 0, 0, 0, 1, 0, 0, 0,
        0, 0, 1, 0, 0, 0, 8, 2, 12, 5
    ]
})


print("=" * 50)
print("NETSENTINEL AI - ISOLATION FOREST TEST")
print("=" * 50)


# Step 1: Extract numerical features
features = extract_features(sample_data)

print("\n1. FEATURE EXTRACTION COMPLETED")
print("Feature shape:", features.shape)


# Step 2: Train the model
model = train_isolation_forest(
    features,
    contamination=0.15,
    random_state=42
)

print("\n2. MODEL TRAINING COMPLETED")


# Step 3: Detect unusual records
results = detect_anomalies(model, features)

print("\n3. DETECTION RESULTS")
print(results)


# Step 4: Generate summary
summary = get_detection_summary(results)

print("\n4. DETECTION SUMMARY")
print(summary)


print("\nTEST COMPLETED")
