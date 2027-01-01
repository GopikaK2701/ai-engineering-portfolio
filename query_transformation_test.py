import chromadb

client = chromadb.Client()

collection = client.create_collection(
    name="query_transformation_demo"
)

documents = [
    "Customers can request refunds subject to company policy.",
    "Orders are usually delivered within 5 to 7 business days.",
    "Damaged products may be considered for replacement after support review."
]

collection.add(
    documents=documents,
    ids=["refund1", "delivery1", "replacement1"]
)



def transform_query(question):

    question = question.lower()

    if "money back" in question or "refund" in question:
        return "What is the refund process?"

    elif "package" in question or "order" in question:
        return "What is the order delivery timeline?"

    elif "broken" in question or "damaged" in question or "defective" in question:
        return "What is the product replacement policy?"

    else: 
        return question


customer_question = input("Enter your question: ")

transformed_question = transform_query(customer_question)

results = collection.query(
    query_texts=[transformed_question],
    n_results=3,
    include=["documents", "distances"]
)

threshold = 1.0

relevant_documents = []

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    if distance < threshold:
        relevant_documents.append(document)

print("\nRelevant Knowledge:")

for document in relevant_documents:
    print("-", document)

print("\nRetrieved Knowledge:")

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    print("Document:", document)
    print("Distance:", distance)
    print()