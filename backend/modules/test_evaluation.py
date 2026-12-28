from backend.modules.evaluation import (
    evaluate_model,
    print_evaluation_report
)

actual_labels = [
    0, 0, 0, 1, 1, 0, 1, 0, 1, 0
]

predicted_labels = [
    0, 0, 1, 1, 1, 0, 0, 0, 1, 0
]

results = evaluate_model(
    actual_labels,
    predicted_labels
)

print_evaluation_report(results)