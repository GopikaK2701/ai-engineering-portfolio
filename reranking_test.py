import chromadb
from sentence_transformers import CrossEncoder

# Step 1: Load Cross-Encoder
model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

# Step 2: Create ChromaDB collection
client = chromadb.Client()

collection = client.create_collection(
    name="reranking_demo"
)

# Step 3: Add knowledge documents
documents = [
    "Customers can request refunds subject to company policy.",
    "Orders are usually delivered within 5 to 7 business days.",
    "Damaged products may be considered for replacement after support review.",
    "Customers should contact support for payment-related issues."
]

collection.add(
    documents=documents,
    ids=["refund1", "delivery1", "replacement1", "payment1"]
)

# Step 4: Customer question
question = "I want to get a refund for my damaged product."

# Step 5: Initial retrieval
results = collection.query(
    query_texts=[question],
    n_results=4
)

retrieved_documents = results["documents"][0]

# Step 6: Prepare question-document pairs
pairs = [
    [question, document]
    for document in retrieved_documents
]

# Step 7: Calculate relevance scores
scores = model.predict(pairs)

# Step 8: Sort documents by relevance
ranked_results = sorted(
    zip(retrieved_documents, scores),
    key=lambda x: x[1],
    reverse=True
)

# Step 9: Select top 2 documents
top_documents = ranked_results[:2]

print("\nTop 2 Reranked Documents:\n")

for document, score in top_documents:
    print(f"Score: {score:.4f}")
    print(f"Document: {document}\n")