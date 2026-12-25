import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="customer_complaints"
)

complaints = [
    "My package arrived damaged.",
    "I want a refund for my purchase.",
    "Where is my order?",
    "The product I received is broken.",
    "I have a problem with my payment."
]

collection.add(
    documents=complaints,
    ids=["1", "2", "3", "4", "5"]
)

print("Customer complaints added successfully!")
print("Total records:", collection.count())

results = collection.query(
    query_texts=["My item arrived in a damaged condition."],
    n_results=2,
    include=["documents", "distances"]
)

print("\nSearch Results:")

for complaint, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    print("Complaint:", complaint)
    print("Distance:", round(distance, 3))
    print()