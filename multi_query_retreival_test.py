
import ollama
import chromadb

# 1. Create ChromaDB collection
client = chromadb.Client()

collection = client.create_collection(
    name="multi_query_demo"
)

# 2. Add company knowledge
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

print("Total documents stored:", collection.count())

# 3. Get customer question
customer_question = input("\nEnter your question: ")

# 4. Generate multiple search queries using LLM
prompt = f"""
You are a query generation assistant.

Generate exactly 3 different search queries
based on the customer's question.

Rules:
1. Preserve the original customer intent.
2. Each query should use different wording.
3. Do not answer the question.
4. Return only the 3 queries.
5. Put each query on a separate line.
6. Do not add explanations.

Customer Question:
{customer_question}
"""

response = ollama.chat(
    model="llama3.2:1b",
    messages=[{"role": "user", "content": prompt}]
)

queries = response["message"]["content"].strip()

print("\nOriginal Question:", customer_question)
print("\nGenerated Queries:")
print(queries)


# 5. Convert generated queries into a Python list
query_list = []

for line in queries.split("\n"):

    line = line.strip().strip('"').strip("'")

    if not line:
        continue

    # Remove numbering such as 1. or 2.
    if line[0].isdigit() and "." in line:
        line = line.split(".", 1)[1].strip()

    # Ignore introductory sentences
    if line.lower().startswith("here are"):
        continue

    if line:
        query_list.append(line)

print("\nCleaned Query List:")
for query in query_list:
    print("-", query)


# 6. Retrieve documents for each query
all_results = []

for query in query_list:

    print("\nSearching for:", query)

    results = collection.query(
        query_texts=[query],
        n_results=2,
        include=["documents", "distances"]
    )

    for document, distance in zip(
        results["documents"][0],
        results["distances"][0]
    ):
        print("Document:", document)
        print("Distance:", distance)

        all_results.append(document)

# 7. Remove duplicate documents
unique_documents = list(dict.fromkeys(all_results))

print("\nUnique Retrieved Documents:")

for document in unique_documents:
    print("-", document)

print("\nTotal Retrieved Documents:", len(all_results))
print("Total Unique Documents:", len(unique_documents))


# 8. Filter relevant documents

threshold = 1.2

relevant_documents = []

for document in unique_documents:

    # Find the distance associated with this document
    best_distance = float("inf")

    for query in query_list:

        results = collection.query(
            query_texts=[query],
            n_results=4,
            include=["documents", "distances"]
        )

        for retrieved_document, distance in zip(
            results["documents"][0],
            results["distances"][0]
        ):

            if (
                retrieved_document == document
                and distance < best_distance
            ):
                best_distance = distance

    if best_distance < threshold:
        relevant_documents.append(document)

print("\nRelevant Documents:")

for document in relevant_documents:
    print("-", document)

print("\nTotal Relevant Documents:", len(relevant_documents))

