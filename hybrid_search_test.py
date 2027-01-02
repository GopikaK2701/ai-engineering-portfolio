import re 
from rank_bm25 import BM25Okapi

# Knowledge base documents
documents = [
    "Customers can request refunds subject to company policy.",
    "Orders are usually delivered within 5 to 7 business days.",
    "Damaged products may be considered for replacement after support review.",
    "Customers should contact support for payment-related issues."
]

# Tokenize documents
tokenized_documents = [
    re.findall(r"\b\w+\b", document.lower())
    for document in documents
]

# Create BM25 model
bm25 = BM25Okapi(tokenized_documents)

# Customer question
query = "refund policy"


# Tokenize query
tokenized_query = re.findall(r"\b\w+\b", query.lower())

# Calculate BM25 scores
scores = bm25.get_scores(tokenized_query)

# Display results
print("\nKeyword Search Results:\n")

for document, score in zip(documents, scores):
    print(f"Score: {score:.4f} | Document: {document}")

semantic_results = [
    "Refund document",
    "Delivery document",
    "Replacement document"
]

keyword_results = [
    "Replacement document",
    "Refund document",
    "Payment document"
]

k = 60

rrf_scores = {}

for results in [semantic_results, keyword_results]:
    for rank, document in enumerate(results, start=1):
        score = 1 / (k + rank)

        if document not in rrf_scores:
            rrf_scores[document] = 0

        rrf_scores[document] += score

ranked_results = sorted(
    rrf_scores.items(),
    key=lambda item: item[1],
    reverse=True
)

print("\nHybrid Search Results:\n")

for document, score in ranked_results:
    print(f"{score:.4f} | {document}")