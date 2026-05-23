"""Compare how different data models handle the same data."""

# Real-world data: a customer with orders
real_world = {
    "customer_name": "Bob",
    "orders": [
        {"product": "laptop", "price": 1200},
        {"product": "keyboard", "price": 75}
    ]
}

# Layer 2: Application model (Python objects)
class Order:
    def __init__(self, product, price):
        self.product = product
        self.price = price

class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []
    
    def add_order(self, order):
        self.orders.append(order)

# Layer 3: Database model representations

# Relational-like (normalized)
relational_customer = {"id": 1, "name": "Bob"}
relational_orders = [
    {"id": 101, "customer_id": 1, "product": "laptop", "price": 1200},
    {"id": 102, "customer_id": 1, "product": "keyboard", "price": 75}
]

# Document-like (denormalized)
document_model = {
    "customer_id": 1,
    "name": "Bob",
    "orders": [
        {"product": "laptop", "price": 1200},
        {"product": "keyboard", "price": 75}
    ]
}

print("✅ Same data, different models")
print(f"Relational: {len(relational_orders)} orders linked to customer {relational_customer['id']}")
print(f"Document: {len(document_model['orders'])} orders nested inside customer")