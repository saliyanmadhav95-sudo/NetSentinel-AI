def evaluate_model(y_true, y_pred):

    if len(y_true) != len(y_pred):
        raise ValueError("Actual and predicted labels must have equal length.")

    if len(y_true) == 0:
        raise ValueError("Input data cannot be empty.")

    # Count predictions
    true_positive = 0
    true_negative = 0
    false_positive = 0
    false_negative = 0

    for actual, predicted in zip(y_true, y_pred):

        if actual == 1 and predicted == 1:
            true_positive += 1

        elif actual == 0 and predicted == 0:
            true_negative += 1

        elif actual == 0 and predicted == 1:
            false_positive += 1

        elif actual == 1 and predicted == 0:
            false_negative += 1

    total = len(y_true)

    accuracy = (true_positive + true_negative) / total

    precision = (
        true_positive / (true_positive + false_positive)
        if (true_positive + false_positive) > 0
        else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if (true_positive + false_negative) > 0
        else 0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if (precision + recall) > 0
        else 0
    )

    return {
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1_score, 4),
        "true_positive": true_positive,
        "true_negative": true_negative,
        "false_positive": false_positive,
        "false_negative": false_negative
    }


def print_evaluation_report(results):

    print("\n" + "=" * 45)
    print("       NETSENTINEL AI EVALUATION")
    print("=" * 45)

    print(f"Accuracy       : {results['accuracy']}")
    print(f"Precision      : {results['precision']}")
    print(f"Recall         : {results['recall']}")
    print(f"F1 Score       : {results['f1_score']}")

    print("\nConfusion Matrix Details:")
    print(f"True Positives : {results['true_positive']}")
    print(f"True Negatives : {results['true_negative']}")
    print(f"False Positives: {results['false_positive']}")
    print(f"False Negatives: {results['false_negative']}")

    print("=" * 45)