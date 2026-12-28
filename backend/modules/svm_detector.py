"""
NetSentinel AI
One-Class SVM Anomaly Detection Module
"""

import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM


def train_one_class_svm(data, nu=0.05):

    """
    Train a One-Class SVM anomaly detection model.

    Parameters:
        data: Pandas DataFrame containing numerical features
        nu: Expected proportion of anomalies (model parameter)

    Returns:
        Trained model
    """

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("svm", OneClassSVM(
            kernel="rbf",
            nu=nu,
            gamma="scale"
        ))
    ])

    model.fit(data)

    return model


def detect_svm_anomalies(data, model):

    """
    Detect potential anomalies using One-Class SVM.
    """

    predictions = model.predict(data)

    decision_scores = model.decision_function(data)

    results = data.copy()

    results["svm_prediction"] = predictions

    results["svm_score"] = decision_scores

    results["svm_status"] = results["svm_prediction"].map(
        {
            1: "Normal",
            -1: "Potential Anomaly"
        }
    )

    return results


def run_svm_detection(data):

    """
    Train and run One-Class SVM on a dataset.
    """

    model = train_one_class_svm(data)

    results = detect_svm_anomalies(data, model)

    return model, results