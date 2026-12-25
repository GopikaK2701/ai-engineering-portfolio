
import chromadb
import ollama

# 1. Create persistent database
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# 2. Get or create collection
collection = client.get_or_create_collection(
    name="company_knowledge"
)

# 3. Company knowledge
documents = [
    "Damaged products can be considered for replacement after review by the support team.",
    "Customers can request refunds, subject to the company's refund policy.",
    "Orders are usually delivered within 5 to 7 business days.",
    "Customers should contact support for payment-related issues."
]

# 4. Store or update knowledge
collection.upsert(
    documents=documents,
    ids=["policy1", "policy2", "policy3", "policy4"]
)

print("Company knowledge stored successfully!")
print("Total documents:", collection.count())

# 5. Customer question
question = "How many days will my refund take?"

# 6. Retrieve relevant documents
results = collection.query(
    query_texts=[question],
    n_results=4,
    include=["documents", "distances"]
)

# 7. Apply distance threshold
threshold = 1.2
relevant_documents = []

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    if distance < threshold:
        relevant_documents.append(document)

# 8. Display relevant knowledge
print("\nRelevant Knowledge:")

for document in relevant_documents:
    print("-", document)

# 9. Display retrieval distances
print("\nRetrieval Results:")

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    print("Document:", document)
    print("Distance:", round(distance, 3))
    print()


# 10. Check whether relevant knowledge exists

if relevant_documents:

    # Combine filtered documents
    context = "\n".join(relevant_documents)

    # Create prompt
    prompt = f"""
    You are a customer support assistant.

    Answer the customer's question using ONLY
    the company knowledge provided below.

    Do not invent company policies or information.

    If the company knowledge does not contain the
    specific information requested, clearly say that
    the information is not available.

    Never guess timelines, eligibility rules, or
    other policy details.

    If the answer is not available in the knowledge,
    say that the support team needs to review the request.

    Company Knowledge:
    {context}

    Customer Question:
    {question}

    Keep the response polite and concise.
    """

    # Ask the LLM
    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    print("\nAI Generated Response:")
    print(response["message"]["content"])

else:

    # Fallback response
    print("\nAI Generated Response:")
    print(
        "I couldn't find relevant information in our "
        "knowledge base. Please contact our support "
        "team for assistance."
    )


