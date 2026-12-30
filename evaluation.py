
import json
import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from classifier import classify_ticket


# Load evaluation dataset
with open(
    "data/evaluation_tickets.json",
    "r",
    encoding="utf-8"
) as file:
    tickets = json.load(file)


categories = [
    "Billing",
    "Technical",
    "Account",
    "Delivery",
    "General"
]

expected_categories = []
predicted_categories = []

expected_priorities = []
predicted_priorities = []

results = []


# Run classification
for ticket in tickets:

    prediction = classify_ticket(
        ticket["ticket_text"],
        ticket["channel"]
    )

    expected_categories.append(
        ticket["expected_category"]
    )

    predicted_categories.append(
        prediction["category"]
    )

    expected_priorities.append(
        ticket["expected_priority"]
    )

    predicted_priorities.append(
        prediction["priority"]
    )

    results.append({
        "ticket_id": ticket["ticket_id"],
        "ticket_text": ticket["ticket_text"],
        "expected_category": ticket["expected_category"],
        "predicted_category": prediction["category"],
        "expected_priority": ticket["expected_priority"],
        "predicted_priority": prediction["priority"],
        "category_correct": (
            ticket["expected_category"] == prediction["category"]
        ),
        "priority_correct": (
            ticket["expected_priority"] == prediction["priority"]
        )
    })


# Create evaluation directory
os.makedirs("evaluation", exist_ok=True)


# Category evaluation
category_accuracy = accuracy_score(
    expected_categories,
    predicted_categories
)

category_report = classification_report(
    expected_categories,
    predicted_categories,
    labels=categories,
    zero_division=0
)

category_matrix = confusion_matrix(
    expected_categories,
    predicted_categories,
    labels=categories
)


# Priority evaluation
priority_labels = ["High", "Medium", "Low"]

priority_accuracy = accuracy_score(
    expected_priorities,
    predicted_priorities
)

priority_report = classification_report(
    expected_priorities,
    predicted_priorities,
    labels=priority_labels,
    zero_division=0
)

priority_matrix = confusion_matrix(
    expected_priorities,
    predicted_priorities,
    labels=priority_labels
)


# Display results
print("\nCATEGORY EVALUATION")
print("-------------------")
print("Accuracy:", round(category_accuracy, 4))
print(category_report)

print("\nPRIORITY EVALUATION")
print("-------------------")
print("Accuracy:", round(priority_accuracy, 4))
print(priority_report)


# Save category confusion matrix
category_display = ConfusionMatrixDisplay(
    confusion_matrix=category_matrix,
    display_labels=categories
)

category_display.plot(
    xticks_rotation=45,
    cmap="Blues"
)

plt.title("Category Confusion Matrix")
plt.tight_layout()

plt.savefig(
    "evaluation/category_confusion_matrix.png"
)

plt.close()


# Save priority confusion matrix
priority_display = ConfusionMatrixDisplay(
    confusion_matrix=priority_matrix,
    display_labels=priority_labels
)

priority_display.plot(
    xticks_rotation=45,
    cmap="Greens"
)

plt.title("Priority Confusion Matrix")
plt.tight_layout()

plt.savefig(
    "evaluation/priority_confusion_matrix.png"
)

plt.close()


# Save individual predictions
df = pd.DataFrame(results)

df.to_csv(
    "evaluation/evaluation_results.csv",
    index=False
)

print("\nEvaluation completed successfully.")
print("Reports saved inside the evaluation folder.")
