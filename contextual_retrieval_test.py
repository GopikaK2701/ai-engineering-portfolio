import chromadb
from sentence_transformers import SentenceTransformer

document = """
Our company offers refunds within 7 days of purchase.
Customers must provide their order ID.
Refund requests are reviewed by the support team.
"""

# Split document into sentences
chunks = [
    sentence.strip()
    for sentence in document.strip().split(".")
    if sentence.strip()
]

# Document-level context
context = "This document describes the company's refund policy."

print("Original and Contextualized Chunks:\n")

for chunk in chunks:

    contextualized_chunk = context + " " + chunk + "."

    print("Original Chunk:", chunk)
    print("Contextualized Chunk:", contextualized_chunk)
    print("-" * 60)



# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.Client()

# Create two collections
original_collection = client.create_collection(
    name="original_chunks"
)

contextual_collection = client.create_collection(
    name="contextual_chunks"
)

# Prepare contextualized chunks
contextualized_chunks = [
    context + " " + chunk + "."
    for chunk in chunks
]

# Store original chunks
original_collection.add(
    documents=chunks,
    ids=["chunk1", "chunk2", "chunk3"]
)

# Store contextualized chunks
contextual_collection.add(
    documents=contextualized_chunks,
    ids=["chunk1", "chunk2", "chunk3"]
)

# Customer question
query = "What information should I provide to request a refund?"

# Generate query embedding
query_embedding = model.encode(query).tolist()

# Search original collection
original_results = original_collection.query(
    query_embeddings=[query_embedding],
    n_results=2
)

# Search contextualized collection
contextual_results = contextual_collection.query(
    query_embeddings=[query_embedding],
    n_results=2
)

print("\nOriginal Chunk Results:")
for doc in original_results["documents"][0]:
    print("-", doc)

print("\nContextualized Chunk Results:")
for doc in contextual_results["documents"][0]:
    print("-", doc)