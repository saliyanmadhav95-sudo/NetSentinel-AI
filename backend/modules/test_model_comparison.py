from backend.modules.model_comparison import (
    compare_detector_results,
    generate_model_summary,
    print_model_comparison
)


def test_model_comparison():

    detector_results = {

        "Isolation Forest": [
            0, 1, 0, 1, 0
        ],

        "Z-Score": [
            0, 1, 1, 1, 0
        ],

        "Rule-Based": [
            0, 1, 0, 1, 1
        ]
    }

    # Test comparison
    comparison = compare_detector_results(
        detector_results
    )

    assert len(comparison) == 5

    assert comparison[0]["anomaly_votes"] == 0

    assert comparison[1]["anomaly_votes"] == 3

    assert comparison[1]["consensus"] == "ALL DETECTORS FLAGGED"

    assert comparison[2]["anomaly_votes"] == 1

    # Test summary
    summary = generate_model_summary(
        detector_results
    )

    assert summary["Isolation Forest"]["anomaly_records"] == 2

    assert summary["Z-Score"]["anomaly_records"] == 3

    assert summary["Rule-Based"]["anomaly_records"] == 3

    # Display results
    print_model_comparison(detector_results)

    print("\nALL MODEL COMPARISON TESTS PASSED!")


if __name__ == "__main__":
    test_model_comparison()