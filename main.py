def display_customers(customers):
    for customer in customers:
        print("Customer Name:", customer["name"])
        print("Customer Query:", customer["query"])
        print("Customer Category:", customer["category"])
        print("Customer Status:", customer["status"])
        print()


customers = [
    {
        "name": "Ravi",
        "query": "Where is my order?",
        "category": "Delivery",
        "status": "Pending"
    },
    {
        "name": "Sanjay",
        "query": "What is the status of my order?",
        "category": "Delivery",
        "status": "Pending"
    },
    {
            "name": "Vijay",
            "query": "I want to cancel my order.",
            "category": "Cancellation",
            "status": "Pending"
    }
]
print("Customer Details:\n")
display_customers(customers)


