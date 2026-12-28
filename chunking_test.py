import chromadb

def split_into_chunks(text, chunk_size, overlap):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap

    return chunks



client = chromadb.Client()

collection = client.create_collection(
    name="chunking_demo"
)

document = """
Customers can request refunds subject to company policy.
Refund requests are reviewed by the support team.
Damaged products may be considered for replacement.
Payment-related issues should be reported to customer support.
"""

chunks = split_into_chunks(
    document,
    chunk_size=100,
    overlap=20
)

collection.add(
    documents=chunks,
    ids=["chunk1", "chunk2", "chunk3"]
)

print("Total chunks stored:", collection.count())

results = collection.query(
    query_texts=["Who reviews refund requests?"],
    n_results=2
)

print("\nRetrieved Chunks:")

for chunk in results["documents"][0]:
    print("-", chunk)