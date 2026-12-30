
import chromadb

# --------------------------------
# 1. Create ChromaDB client
# --------------------------------

client = chromadb.Client()

small_collection = client.create_collection(
    name="small_chunks"
)

large_collection = client.create_collection(
    name="large_chunks"
)

sentence_collection = client.create_collection(
    name="sentence_chunks"
)

# --------------------------------
# 2. Original document
# --------------------------------

document = """Customers can request refunds subject to company policy.
Refund requests are reviewed by the support team.
Customers should provide their order details.
Damaged products may be considered for replacement."""

# --------------------------------
# 3. Small chunks: 30 characters
# --------------------------------

small_chunks = []

for i in range(0, len(document), 30):
    chunk = document[i:i + 30]
    small_chunks.append(chunk)

# --------------------------------
# 4. Large chunks: 2 sentences
# --------------------------------

sentences = [
    sentence.strip()
    for sentence in document.split(".")
    if sentence.strip()
]

large_chunks = []

for i in range(0, len(sentences), 2):
    chunk = ". ".join(sentences[i:i + 2])
    large_chunks.append(chunk)

# --------------------------------
# 5. Sentence-based chunks
# --------------------------------

sentence_chunks = [
    sentence.strip()
    for sentence in document.split(".")
    if sentence.strip()
]

# --------------------------------
# 6. Store chunks in ChromaDB
# --------------------------------

small_collection.add(
    documents=small_chunks,
    ids=[f"small{i}" for i in range(len(small_chunks))]
)

large_collection.add(
    documents=large_chunks,
    ids=[f"large{i}" for i in range(len(large_chunks))]
)

sentence_collection.add(
    documents=sentence_chunks,
    ids=[f"sentence{i}" for i in range(len(sentence_chunks))]
)

print("Small chunks stored:", small_collection.count())
print("Large chunks stored:", large_collection.count())
print("Sentence chunks stored:", sentence_collection.count())

# --------------------------------
# 7. Customer question
# --------------------------------

question = "Who reviews refund requests?"

# --------------------------------
# 8. Retrieve small chunks
# --------------------------------

small_results = small_collection.query(
    query_texts=[question],
    n_results=3,
    include=["documents", "distances"]
)

print("\nSmall Chunk Results:")

for chunk, distance in zip(
    small_results["documents"][0],
    small_results["distances"][0]
):
    print("Chunk:", chunk)
    print("Distance:", distance)

# --------------------------------
# 9. Retrieve large chunks
# --------------------------------

large_results = large_collection.query(
    query_texts=[question],
    n_results=2,
    include=["documents", "distances"]
)

print("\nLarge Chunk Results:")

for chunk, distance in zip(
    large_results["documents"][0],
    large_results["distances"][0]
):
    print("Chunk:", chunk)
    print("Distance:", distance)

# --------------------------------
# 10. Retrieve sentence-based chunks
# --------------------------------

sentence_results = sentence_collection.query(
    query_texts=[question],
    n_results=3,
    include=["documents", "distances"]
)

print("\nSentence-based Chunk Results:")

for chunk, distance in zip(
    sentence_results["documents"][0],
    sentence_results["distances"][0]
):
    print("Chunk:", chunk)
    print("Distance:", distance)

# --------------------------------
# 11. Similarity Threshold Filtering
# --------------------------------

threshold = 1.0

print("\nFiltered Sentence-based Results:")

for chunk, distance in zip(
    sentence_results["documents"][0],
    sentence_results["distances"][0]
):
    if distance < threshold:
        print("Relevant Chunk:", chunk)
        print("Distance:", distance)
    else:
        print("Rejected Chunk:", chunk)
        print("Distance:", distance)