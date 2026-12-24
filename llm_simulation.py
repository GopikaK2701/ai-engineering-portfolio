import json

complaint = input("Enter customer complaint: ")

# Simulated LLM response
llm_response = """
{
    "issue": "Damaged product",
    "category": "Refund",
    "sentiment": "Negative",
    "response": "We are sorry for the inconvenience. We will help you."
}
"""

result = json.loads(llm_response)

print("\nCustomer Complaint:", complaint)
print("Issue:", result["issue"])
print("Category:", result["category"])
print("Sentiment:", result["sentiment"])
print("Response:", result["response"])