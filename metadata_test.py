documents = [
    {
        "text": "Customers can request refunds subject to company policy.",
        "category": "Refund"
    },
    {
        "text": "Orders are usually delivered within 5 to 7 business days.",
        "category": "Delivery"
    },
    {
        "text": "Damaged products can be considered for replacement.",
        "category": "Replacement"
    },
    {
        "text": "Customers should contact support for payment issues.",
        "category": "Payment"
    }
]

for document in documents:
    print("Category:", document["category"])
    print("Content:", document["text"])
    print()