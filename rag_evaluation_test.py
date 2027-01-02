
# Day 25: RAG Evaluation
# Precision, Recall, F1 Score and Multiple Query Evaluation


# --------------------------------
# PART 1: Single Query Evaluation
# --------------------------------

relevant_retrieved = 8
total_retrieved = 10
total_relevant = 10

precision = relevant_retrieved / total_retrieved
recall = relevant_retrieved / total_relevant

if precision + recall > 0:
    f1_score = 2 * (precision * recall) / (precision + recall)
else:
    f1_score = 0

print("RAG Evaluation Results:\n")

print(f"Precision: {precision:.2%}")
print(f"Recall: {recall:.2%}")
print(f"F1 Score: {f1_score:.2%}")


# --------------------------------
# PART 2: Multiple Query Evaluation
# --------------------------------

evaluation_data = [
    {
        "query": "Refund policy",
        "relevant_retrieved": 2,
        "total_retrieved": 3,
        "total_relevant": 4
    },
    {
        "query": "Delivery time",
        "relevant_retrieved": 2,
        "total_retrieved": 2,
        "total_relevant": 2
    },
    {
        "query": "Payment issue",
        "relevant_retrieved": 3,
        "total_retrieved": 4,
        "total_relevant": 5
    }
]

print("\nMultiple Query Evaluation:\n")

# Store individual query metrics for averaging
precision_scores = []
recall_scores = []
f1_scores = []

for item in evaluation_data:

    precision = (
        item["relevant_retrieved"] / item["total_retrieved"]
    )

    recall = (
        item["relevant_retrieved"] / item["total_relevant"]
    )

    if precision + recall > 0:
        f1 = 2 * (precision * recall) / (precision + recall)
    else:
        f1 = 0

    precision_scores.append(precision)
    recall_scores.append(recall)
    f1_scores.append(f1)

    print("Query:", item["query"])
    print(f"Precision: {precision:.2%}")
    print(f"Recall: {recall:.2%}")
    print(f"F1 Score: {f1:.2%}")
    print("-" * 40)


# --------------------------------
# PART 3: Macro Average Evaluation
# --------------------------------

avg_precision = sum(precision_scores) / len(precision_scores)
avg_recall = sum(recall_scores) / len(recall_scores)
avg_f1 = sum(f1_scores) / len(f1_scores)

print("\nMacro Average Results:\n")

print(f"Average Precision: {avg_precision:.2%}")
print(f"Average Recall: {avg_recall:.2%}")
print(f"Average F1 Score: {avg_f1:.2%}")
