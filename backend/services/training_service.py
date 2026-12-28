import os
import time
import json
import joblib
import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.svm import OneClassSVM

from backend.utils.config import PROJECT_ROOT


MODEL_DIR = os.path.join(
    str(PROJECT_ROOT),
    "backend",
    "models",
    "trained"
)

os.makedirs(MODEL_DIR, exist_ok=True)


def prepare_features(df):
    """
    Prepare numerical features for unsupervised ML.
    """

    df = df.copy()

    # Normalize column names
    df.columns = [
        str(col).strip().lower().replace(" ", "_")
        for col in df.columns
    ]

    # Remove likely identifiers and label columns
    excluded_words = [
        "id",
        "label",
        "class",
        "target",
        "attack",
        "anomaly",
        "timestamp",
        "date",
        "time",
        "ip",
        "address",
        "name"
    ]

    feature_columns = []

    for column in df.columns:

        if any(word in column for word in excluded_words):
            continue

        if pd.api.types.is_numeric_dtype(df[column]):
            feature_columns.append(column)

    if not feature_columns:
        raise ValueError(
            "No usable numerical feature columns found in dataset."
        )

    X = df[feature_columns].copy()

    # Convert infinity values to NaN
    X = X.replace([float("inf"), float("-inf")], float("nan"))

    # Remove completely empty columns
    X = X.dropna(axis=1, how="all")

    # Remove constant columns
    X = X.loc[:, X.nunique(dropna=True) > 1]

    if X.empty:
        raise ValueError(
            "Dataset has no usable varying numerical features."
        )

    return X, list(X.columns)


def create_preprocessor():

    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])


def train_models(dataset_id):

    from backend.services.dataset_service import load_dataset

    # Load uploaded dataset
    df = load_dataset(dataset_id)

    if not isinstance(df, pd.DataFrame):
        df = pd.DataFrame(df)

    if len(df) < 20:
        raise ValueError(
            "Dataset needs at least 20 rows for model training."
        )

    X, feature_columns = prepare_features(df)

    # Preprocess features
    preprocessing = create_preprocessor()

    X_processed = preprocessing.fit_transform(X)

    results = {}

    models = {
        "Isolation Forest": IsolationForest(
            n_estimators=100,
            contamination="auto",
            random_state=42
        ),

        "Local Outlier Factor": LocalOutlierFactor(
            n_neighbors=min(20, len(X_processed) - 1),
            contamination="auto",
            novelty=True
        ),

        "One-Class SVM": OneClassSVM(
            kernel="rbf",
            gamma="scale",
            nu=0.05
        )
    }

    for model_name, model in models.items():

        try:

            start_time = time.time()

            model.fit(X_processed)

            training_time = round(
                time.time() - start_time,
                4
            )

            # Predict on training data
            predictions = model.predict(X_processed)

            # sklearn: -1 = anomaly, 1 = normal
            anomaly_count = int(
                (predictions == -1).sum()
            )

            normal_count = int(
                (predictions == 1).sum()
            )

            anomaly_percentage = round(
                (anomaly_count / len(predictions)) * 100,
                2
            )

            model_filename = (
                model_name.lower()
                .replace(" ", "_")
                + ".joblib"
            )

            model_path = os.path.join(
                MODEL_DIR,
                model_filename
            )

            # Save model and preprocessing together
            joblib.dump(
                {
                    "model": model,
                    "preprocessor": preprocessing,
                    "feature_columns": feature_columns,
                    "model_name": model_name,
                    "dataset_id": dataset_id
                },
                model_path
            )

            results[model_name] = {
                "status": "trained",
                "training_time_seconds": training_time,
                "total_records": len(X_processed),
                "normal_records": normal_count,
                "anomaly_records": anomaly_count,
                "anomaly_percentage": anomaly_percentage,
                "model_path": model_path
            }

        except Exception as error:

            results[model_name] = {
                "status": "failed",
                "error": str(error)
            }

    # Save training metadata
    metadata = {
        "dataset_id": dataset_id,
        "records_used": len(X_processed),
        "features_used": feature_columns,
        "trained_at": time.strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "models": results
    }

    metadata_path = os.path.join(
        MODEL_DIR,
        "training_results.json"
    )

    with open(metadata_path, "w") as file:
        json.dump(metadata, file, indent=4)

    return {
        "status": "completed",
        "dataset_id": dataset_id,
        "records_used": len(X_processed),
        "features_used": feature_columns,
        "models": results
    }