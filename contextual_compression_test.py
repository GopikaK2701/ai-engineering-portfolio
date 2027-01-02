
import re
from sentence_transformers import SentenceTransformer, util

# ----------------------------------
# 1. Original Knowledge Base
# ----------------------------------

document = """
Our company offers refunds within 7 days of purchase.
Customers must provide their order ID.
Refund requests are reviewed by the support team.
Orders are usually delivered within 5 to 7 business days.
Customers should contact support for payment-related issues.
"""

query = "What is the delivery time?"

# ----------------------------------
# 2. Split Document into Sentences
# ----------------------------------

chunks = [
    sentence.strip()
    for sentence in document.strip().split(".")
    if sentence.strip()
]

print("Original Document:\n")
print(document)

# ----------------------------------
# 3. Basic Keyword Compression
# ----------------------------------

stop_words = {
    "the", "is", "are", "a", "an",
    "what", "when", "where", "how",
    "and", "of", "to", "in"
}

query_words = set(
    re.findall(r"\b\w+\b", query.lower())
)

query_words = query_words - stop_words

print("\nCleaned Query Words:")
print(query_words)

print("\nKeyword Search Results:\n")

keyword_results = []

for chunk in chunks:
    chunk_words = set(
        re.findall(r"\b\w+\b", chunk.lower())
    )

    matching_words = query_words.intersection(chunk_words)

    print("Chunk:", chunk)
    print("Matching words:", matching_words)

    if matching_words:
        keyword_results.append(chunk)

print("\nKeyword Compressed Results:\n")

for result in keyword_results:
    print("-", result)

# ----------------------------------
# 4. Load Embedding Model
# ----------------------------------

print("\nLoading Embedding Model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# ----------------------------------
# 5. Generate Embeddings
# ----------------------------------

query_embedding = model.encode(
    query,
    convert_to_tensor=True
)

document_embeddings = model.encode(
    chunks,
    convert_to_tensor=True
)

# ----------------------------------
# 6. Calculate Semantic Similarity
# ----------------------------------

scores = util.cos_sim(
    query_embedding,
    document_embeddings
)[0]

print("\nSemantic Similarity Results:\n")

for chunk, score in zip(chunks, scores):
    print(f"Score: {score.item():.4f} | {chunk}")

# ----------------------------------
# 7. Semantic Compression
# ----------------------------------

threshold = 0.4

compressed_results = []

for chunk, score in zip(chunks, scores):

    if score.item() >= threshold:
        compressed_results.append(chunk)

print("\nContextually Compressed Results:\n")

if compressed_results:
    for result in compressed_results:
        print("-", result)
else:
    print("No relevant information found.")

# ----------------------------------
# 8. Final Summary
# ----------------------------------

print("\nCompression Summary:")
print("Original chunks:", len(chunks))
print("Keyword compressed chunks:", len(keyword_results))
print("Semantic compressed chunks:", len(compressed_results))
print("Similarity threshold:", threshold)
