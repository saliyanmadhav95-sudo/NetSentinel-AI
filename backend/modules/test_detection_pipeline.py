
from backend.modules.detection_pipeline import DetectionPipeline


def test_pipeline():

    # Sample event for testing only
    sample_event = {
        "login_hour": 2,
        "session_duration_min": 180,
        "data_usage_mb": 2500,
        "failed_auth_count": 6
    }

    # Dummy components to test the pipeline structure
    def validate(data):
        return True

    def preprocess(data):
        return data

    def extract_features(data):
        return data

    def dummy_detector(data):
        return {
            "anomaly_detected": True,
            "message": "Test anomaly indicator"
        }

    def score(data):
        return {
            "risk_score": 90,
            "risk_level": "HIGH",
            "reasons": [
                "Test indicators detected"
            ]
        }

    def explain(event, detector_results, risk):
        return {
            "summary": "Test explanation",
            "detectors": detector_results
        }

    def alert(risk, explanation):
        return {
            "alert_generated": True,
            "severity": risk["risk_level"]
        }

    pipeline = DetectionPipeline(
        validator=validate,
        preprocessor=preprocess,
        feature_extractor=extract_features,
        detectors={
            "Test Detector": dummy_detector
        },
        scorer=score,
        explainer=explain,
        alert_manager=alert
    )

    result = pipeline.analyze(sample_event)

    print("\n========== PIPELINE TEST ==========")
    print(result)
    print("=================================")

    assert result["status"] == "completed"
    assert result["risk_assessment"]["risk_score"] == 90
    assert result["alert"]["alert_generated"] is True

    print("\nALL PIPELINE TESTS PASSED!")


if __name__ == "__main__":
    test_pipeline()
