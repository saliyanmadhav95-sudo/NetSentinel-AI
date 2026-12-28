"""
NetSentinel AI - Explanation Engine

Converts anomaly detection results into understandable
explanations for human review.

This module does not independently determine whether
an event is malicious.
"""


def generate_explanation(
    event,
    risk_result,
    model_results=None
):
    """
    Generate a structured explanation for an event.

    Parameters:
        event: Dictionary containing network event features.
        risk_result: Result returned by anomaly_scoring.py.
        model_results: Optional results from ML algorithms.

    Returns:
        Dictionary containing explanation details.
    """

    if model_results is None:
        model_results = {}

    risk_score = risk_result.get("risk_score", 0)
    risk_level = risk_result.get("risk_level", "UNKNOWN")
    reasons = risk_result.get("reasons", [])

    # ----------------------------------------
    # 1. Create explanation summary
    # ----------------------------------------

    if risk_level == "CRITICAL":
        summary = (
            "This event received a critical risk score "
            "because multiple unusual indicators were detected."
        )

    elif risk_level == "HIGH":
        summary = (
            "This event contains several significant "
            "unusual indicators and requires review."
        )

    elif risk_level == "MEDIUM":
        summary = (
            "This event contains some unusual indicators "
            "that may require further investigation."
        )

    elif risk_level == "LOW":
        summary = (
            "This event contains relatively few unusual "
            "indicators based on the current assessment."
        )

    else:
        summary = (
            "The event could not be assigned a recognized "
            "risk category."
        )

    # ----------------------------------------
    # 2. Extract important event information
    # ----------------------------------------

    event_details = {
        "login_hour": event.get("login_hour"),
        "session_duration_min": event.get(
            "session_duration_min"
        ),
        "data_usage_mb": event.get("data_usage_mb"),
        "failed_auth_count": event.get(
            "failed_auth_count"
        )
    }

    # ----------------------------------------
    # 3. Generate feature explanations
    # ----------------------------------------

    feature_explanations = []

    for reason in reasons:

        explanation = {
            "indicator": reason,
            "description": ""
        }

        if reason == "Unusual login time":
            explanation["description"] = (
                "The recorded login time falls outside "
                "the configured usual time range."
            )

        elif reason == (
            "High number of failed authentication attempts"
        ):
            explanation["description"] = (
                "Multiple failed authentication attempts "
                "were recorded for this event."
            )

        elif reason == (
            "Multiple failed authentication attempts"
        ):
            explanation["description"] = (
                "Several authentication failures "
                "were recorded."
            )

        elif reason == (
            "Failed authentication attempts detected"
        ):
            explanation["description"] = (
                "One or more authentication failures "
                "were recorded."
            )

        elif reason == "Very high data usage":
            explanation["description"] = (
                "The recorded data usage exceeded "
                "the configured high-usage threshold."
            )

        elif reason == "High data usage":
            explanation["description"] = (
                "The recorded data usage was higher "
                "than the configured threshold."
            )

        elif reason == "Elevated data usage":
            explanation["description"] = (
                "The recorded data usage was elevated "
                "relative to the configured threshold."
            )

        elif reason == "Unusually long session":
            explanation["description"] = (
                "The recorded session duration exceeded "
                "the configured duration threshold."
            )

        elif reason == "Extended session duration":
            explanation["description"] = (
                "The session duration was longer "
                "than the configured expected range."
            )

        else:
            explanation["description"] = (
                "This indicator contributed to "
                "the risk assessment."
            )

        feature_explanations.append(explanation)

    # ----------------------------------------
    # 4. Model agreement information
    # ----------------------------------------

    detected_models = []
    model_agreement = "Not available"

    for model_name, model_result in model_results.items():

        if isinstance(model_result, dict):

            prediction = model_result.get(
                "prediction",
                model_result.get("is_anomaly")
            )

            if prediction in [1, True, "ANOMALY", "anomaly"]:
                detected_models.append(model_name)

    if model_results:

        total_models = len(model_results)

        agreeing_models = len(detected_models)

        model_agreement = {
            "models_checked": total_models,
            "models_flagged": agreeing_models,
            "models_detecting_anomaly": detected_models
        }

    # ----------------------------------------
    # 5. Recommended review action
    # ----------------------------------------

    if risk_level in ["CRITICAL", "HIGH"]:

        recommended_action = (
            "Prioritize this event for human review. "
            "Verify whether the activity is expected "
            "before making any decisions."
        )

    elif risk_level == "MEDIUM":

        recommended_action = (
            "Review the event when appropriate and "
            "check whether similar indicators appear "
            "in related events."
        )

    else:

        recommended_action = (
            "No immediate review is suggested based "
            "on the current indicators. Continue "
            "normal monitoring."
        )

    # ----------------------------------------
    # 6. Confidence limitation
    # ----------------------------------------

    limitation = (
        "This assessment is based on configured "
        "thresholds and model outputs. An anomaly "
        "does not automatically mean malicious activity."
    )

    # ----------------------------------------
    # 7. Final explanation object
    # ----------------------------------------

    explanation_result = {

        "risk_score": risk_score,

        "risk_level": risk_level,

        "summary": summary,

        "event_details": event_details,

        "indicators": feature_explanations,

        "model_agreement": model_agreement,

        "recommended_action": recommended_action,

        "limitation": limitation

    }

    return explanation_result


# --------------------------------------------
# PRINT REPORT
# --------------------------------------------

def print_explanation_report(explanation):

    print("\n")
    print("=" * 60)
    print("NETSENTINEL AI - EXPLANATION REPORT")
    print("=" * 60)

    print(
        "\nRisk Score:",
        explanation["risk_score"],
        "/100"
    )

    print(
        "Risk Level:",
        explanation["risk_level"]
    )

    print("\nSummary:")
    print(explanation["summary"])

    print("\nEvent Details:")

    for key, value in explanation["event_details"].items():

        if value is not None:

            print(f"- {key}: {value}")

    print("\nDetected Indicators:")

    if explanation["indicators"]:

        for indicator in explanation["indicators"]:

            print(
                f"\n- {indicator['indicator']}"
            )

            print(
                f"  Explanation: "
                f"{indicator['description']}"
            )

    else:

        print("- No unusual indicators detected.")

    print("\nModel Agreement:")

    print(explanation["model_agreement"])

    print("\nRecommended Action:")

    print(explanation["recommended_action"])

    print("\nImportant Limitation:")

    print(explanation["limitation"])

    print("=" * 60)