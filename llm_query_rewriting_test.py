
import ollama
import chromadb

# --------------------------------
# 1. Create ChromaDB collection
# --------------------------------

client = chromadb.Client()

collection = client.create_collection(
    name="llm_query_rewriting_demo"
)

# --------------------------------
# 2. Add company knowledge
# --------------------------------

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

# --------------------------------
# 3. Get customer question
# --------------------------------

customer_question = input("\nEnter your question: ")

# --------------------------------
# 4. Rewrite customer query using LLM
# --------------------------------

prompt = f"""
You are a query rewriting assistant.

Rewrite the customer's question into a short,
clear search query for a customer support
knowledge base.

Rules:
1. Return only the rewritten query.
2. Do not provide explanations.
3. Do not write Python code.
4. Preserve the original meaning.
5. Identify the customer's main intent.
6. Preserve the requested action: refund,
   replacement, delivery inquiry, or payment issue.
7. Never change a refund request into an
   order cancellation request.
8. If the intent is unclear, preserve the
   original question instead of guessing.
9. Return exactly ONE search query.
10. Do not generate alternative queries.
11. Do not use quotation marks.
12. Do not use bullet points or numbering.
13. Return only one line of text.

Customer Question:
{customer_question}
"""

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

rewritten_query = response["message"]["content"].strip()

if not rewritten_query:
    print("Warning: Empty rewritten query.")
    print("Using original customer question.")
    rewritten_query = customer_question

# --------------------------------
# 5. Validate rewritten query
# --------------------------------

rewritten_query = rewritten_query.strip('"').strip("'").strip()

invalid_phrases = [
    "can't fulfill",
    "cannot fulfill",
    "unable to fulfill"
]

if (
    not rewritten_query
    or any(
        phrase in rewritten_query.lower()
        for phrase in invalid_phrases
    )
):
    print("\nInvalid rewritten query.")
    print("Using original customer question.")
    rewritten_query = customer_question

# --------------------------------
# 6. Display original and rewritten queries
# --------------------------------

print("\nOriginal Question:", customer_question)
print("Rewritten Query:", rewritten_query)

# --------------------------------
# 7. Retrieve knowledge from ChromaDB
# --------------------------------

results = collection.query(
    query_texts=[rewritten_query],
    n_results=2,
    include=["documents", "distances"]
)

print("\nRetrieved Knowledge:")

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    print("Document:", document)
    print("Distance:", distance)
    print()

# --------------------------------
# 8. Apply similarity threshold
# --------------------------------

threshold = 1.1

relevant_documents = []

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    if distance < threshold:
        relevant_documents.append(document)

print("\nRelevant Knowledge:")

if relevant_documents:
    for document in relevant_documents:
        print("-", document)
else:
    print("No sufficiently relevant information found.")
