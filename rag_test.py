import chromadb
import ollama

# Create persistent database
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Get or create collection
collection = client.get_or_create_collection(
    name="company_knowledge"
)

# Company knowledge
documents = [
    "Damaged products can be considered for replacement after review by the support team.",
    "Customers can request refunds, subject to the company's refund policy.",
    "Orders are usually delivered within 5 to 7 business days.",
    "Customers should contact support for payment-related issues."
]

# Store knowledge
collection.add(
    documents=documents,
    ids=["policy1", "policy2", "policy3", "policy4"]
)

print("Company knowledge stored successfully!")
print("Total documents:", collection.count())

question = "My product arrived broken. Can I get a replacement?"

results = collection.query(
    query_texts=[question],
    n_results=2
)

print("\nCustomer Question:", question)

print("\nRetrieved Knowledge:")

for document in results["documents"][0]:
    print("-", document)



# Combine retrieved documents
context = "\n".join(results["documents"][0])

# Create prompt
prompt = f"""
You are a customer support assistant.

Answer the customer's question using ONLY the
company knowledge provided below.

If the answer is not available in the knowledge,
say that the support team needs to review the request.

Company Knowledge:
{context}

Customer Question:
{question}

Rules:
1. Answer only the customer's specific question.
2. Use only relevant company knowledge.
3. Do not mention unrelated policies.
4. Never approve or reject a replacement or refund.
5. Explain when support-team review is required.
6. Do not invent company policies.
7. Keep the response polite and concise.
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