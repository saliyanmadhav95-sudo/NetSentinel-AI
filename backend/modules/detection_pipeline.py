
"""
NetSentinel AI - Detection Pipeline

Coordinates validation, preprocessing, feature extraction,
detection, scoring, explanation, and alert generation.
"""

from datetime import datetime


class DetectionPipeline:

    def __init__(
        self,
        validator=None,
        preprocessor=None,
        feature_extractor=None,
        detectors=None,
        scorer=None,
        explainer=None,
        alert_manager=None
    ):

        self.validator = validator
        self.preprocessor = preprocessor
        self.feature_extractor = feature_extractor
        self.detectors = detectors or {}
        self.scorer = scorer
        self.explainer = explainer
        self.alert_manager = alert_manager

    def analyze(self, event):

        report = {
            "timestamp": datetime.now().isoformat(),
            "status": "processing",
            "input_event": event,
            "validation": None,
            "features": None,
            "detector_results": {},
            "risk_assessment": None,
            "explanation": None,
            "alert": None,
            "errors": []
        }

        try:

            # STEP 1: VALIDATION
            if self.validator:
                validation_result = self.validator(event)
                report["validation"] = validation_result

                if validation_result is False:
                    report["status"] = "rejected"
                    return report

            # STEP 2: PREPROCESSING
            processed_data = event

            if self.preprocessor:
                processed_data = self.preprocessor(event)

            # STEP 3: FEATURE EXTRACTION
            features = processed_data

            if self.feature_extractor:
                features = self.feature_extractor(processed_data)

            report["features"] = features

            # STEP 4: RUN DETECTORS
            for detector_name, detector_function in self.detectors.items():

                try:
                    detector_result = detector_function(features)

                    report["detector_results"][detector_name] = (
                        detector_result
                    )

                except Exception as detector_error:

                    report["errors"].append(
                        f"{detector_name} failed: {str(detector_error)}"
                    )

            # STEP 5: RISK SCORING
            if self.scorer:
                report["risk_assessment"] = self.scorer(event)

            # STEP 6: EXPLANATION
            if self.explainer:

                report["explanation"] = self.explainer(
                    event,
                    report["detector_results"],
                    report["risk_assessment"]
                )

            # STEP 7: ALERT GENERATION
            if self.alert_manager:

                report["alert"] = self.alert_manager(
                    report["risk_assessment"],
                    report["explanation"]
                )

            report["status"] = "completed"

        except Exception as error:

            report["status"] = "failed"

            report["errors"].append(
                f"Pipeline error: {str(error)}"
            )

        return report
