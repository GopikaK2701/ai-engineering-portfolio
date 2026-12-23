class Customer:
    def __init__(self, name, query, status):
        self.name = name
        self.query = query
        self.status = status

    def display_details(self):
        print("Customer:", self.name)
        print("Query:", self.query)
        print("Status:", self.status)

    def response_time(self):
        print("Response within 24 hours")

    def update_status(self, status):
        self.status = status
        print("Status updated successfully!")

class PremiumCustomer(Customer):
    def response_time(self):
        print("Priority response within 1 hour")


customer1 = Customer("Ravi", "Where is my order?", "Pending")
customer2 = PremiumCustomer("Anu", "I need a refund.", "In Progress")

customer1.display_details()
customer1.response_time()

print()

customer2.display_details()
customer2.response_time()

print("\nUpdating Ravi's status...")

customer1.update_status("Resolved")
customer1.display_details()