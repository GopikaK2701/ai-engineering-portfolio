from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

def find_best_match(new_complaint, complaints, model):

    complaint_embeddings = model.encode(complaints)

    new_embedding = model.encode([new_complaint])

    similarity_scores = cosine_similarity(
        new_embedding,
        complaint_embeddings
    )

    best_match_index = similarity_scores[0].argmax()

    best_match = complaints[best_match_index]

    best_score = similarity_scores[0][best_match_index]

    threshold = 0.50

    if best_score >= threshold:
        return best_match, best_score
    else:
        return None, best_score


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Existing customer complaints
complaints = [
    "My package arrived damaged.",
    "I want a refund for my purchase.",
    "Where is my order?",
    "The product I received is broken.",
    "I have a problem with my payment.",
    "I want to return the product."
]

# Get a new complaint
new_complaint = input("\nEnter a new customer complaint: ")

# Find the closest matching complaint
best_match, best_score = find_best_match(
    new_complaint,
    complaints,
    model
)

# Display the result
if best_match is not None:
    print("\nBest Matching Complaint:", best_match)
    print("Similarity Score:", round(float(best_score), 3))
else:
    print("\nNo sufficiently similar complaint found.")
    print("Best Similarity Score:", round(float(best_score), 3))