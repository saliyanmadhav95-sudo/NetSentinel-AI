from collections import defaultdict


def compare_detector_results(detector_results):
    """
    Compare outputs from different anomaly detectors.

    detector_results format:

    {
        "Isolation Forest": [0, 1, 0, 1],
        "Z-Score": [0, 0, 1, 1],
        "Rule-Based": [0, 1, 1, 1]
    }

    0 = Normal
    1 = Anomaly
    """

    if not detector_results:
        raise ValueError("Detector results cannot be empty.")

    detector_names = list(detector_results.keys())

    record_count = len(next(iter(detector_results.values())))

    # Validate consistent result lengths
    for detector, predictions in detector_results.items():

        if len(predictions) != record_count:
            raise ValueError(
                f"{detector} has inconsistent prediction length."
            )

    comparison = []

    for record_index in range(record_count):

        votes = {}

        anomaly_votes = 0

        for detector_name, predictions in detector_results.items():

            prediction = predictions[record_index]

            votes[detector_name] = prediction

            if prediction == 1:
                anomaly_votes += 1

        total_detectors = len(detector_names)

        consensus_percentage = (
            anomaly_votes / total_detectors
        ) * 100

        if anomaly_votes == total_detectors:

            consensus = "ALL DETECTORS FLAGGED"

        elif anomaly_votes >= total_detectors / 2:

            consensus = "HIGH AGREEMENT"

        elif anomaly_votes > 0:

            consensus = "PARTIAL AGREEMENT"

        else:

            consensus = "NO ANOMALY DETECTED"

        comparison.append({
            "record_index": record_index,
            "detector_votes": votes,
            "anomaly_votes": anomaly_votes,
            "total_detectors": total_detectors,
            "consensus_percentage": round(
                consensus_percentage, 2
            ),
            "consensus": consensus
        })

    return comparison


def generate_model_summary(detector_results):

    summary = {}

    for detector_name, predictions in detector_results.items():

        anomaly_count = sum(predictions)

        normal_count = len(predictions) - anomaly_count

        anomaly_percentage = (
            anomaly_count / len(predictions) * 100
            if predictions else 0
        )

        summary[detector_name] = {
            "total_records": len(predictions),
            "normal_records": normal_count,
            "anomaly_records": anomaly_count,
            "anomaly_percentage": round(
                anomaly_percentage, 2
            )
        }

    return summary


def print_model_comparison(detector_results):

    print("\n" + "=" * 65)
    print("NETSENTINEL AI - MODEL COMPARISON")
    print("=" * 65)

    summary = generate_model_summary(detector_results)

    for detector_name, metrics in summary.items():

        print(f"\nDetector: {detector_name}")

        print(
            f"Total Records: "
            f"{metrics['total_records']}"
        )

        print(
            f"Normal Records: "
            f"{metrics['normal_records']}"
        )

        print(
            f"Anomaly Records: "
            f"{metrics['anomaly_records']}"
        )

        print(
            f"Anomaly Percentage: "
            f"{metrics['anomaly_percentage']}%"
        )

    print("\n" + "=" * 65)