import pandas as pd

from backend.modules.preprocessing import preprocess_network_dataset

print("NETSENTINEL AI")
print("Testing preprocessing module...")

data = pd.DataFrame({
    "login_hour": [9, 10, None, 3],
    "session_duration_min": [30, 45, 60, 10],
    "data_usage_mb": [100, 200, 300, 20],
    "failed_auth_count": [0, 1, 2, 8]
})

print("\nOriginal dataset:")
print(data)

cleaned_data = preprocess_network_dataset(data)

print("\nCleaned dataset:")
print(cleaned_data)

print("\nMissing values:")
print(cleaned_data.isnull().sum())

print("\nTEST COMPLETED")