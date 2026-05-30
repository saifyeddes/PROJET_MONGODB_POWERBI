from pymongo import MongoClient
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# Connexion à MongoDB local
client = MongoClient("mongodb://localhost:27017")

# Base de données
db = client["shop_dashboard"]

# Collections
customers_col = db["customers"]
products_col = db["products"]
orders_col = db["orders"]

# Nettoyer les anciennes données
customers_col.delete_many({})
products_col.delete_many({})
orders_col.delete_many({})

cities = ["Tunis", "Sfax", "Sousse", "Nabeul", "Monastir", "Bizerte"]
categories = ["Electronics", "Clothing", "Books", "Beauty", "Home"]
statuses = ["Delivered", "Pending", "Cancelled"]

# 1. Générer les clients
customers = []

for i in range(1, 101):
    customers.append({
        "customer_id": f"C{i:03}",
        "name": fake.name(),
        "city": random.choice(cities),
        "gender": random.choice(["Male", "Female"]),
        "age": random.randint(18, 60)
    })

customers_col.insert_many(customers)

# 2. Générer les produits
products = []

for i in range(1, 31):
    category = random.choice(categories)
    products.append({
        "product_id": f"P{i:03}",
        "product_name": f"{category} Product {i}",
        "category": category,
        "price": random.randint(20, 2000)
    })

products_col.insert_many(products)

# 3. Générer les commandes
orders = []
start_date = datetime(2026, 1, 1)

for i in range(1, 501):
    customer = random.choice(customers)
    product = random.choice(products)
    order_date = start_date + timedelta(days=random.randint(0, 150))

    orders.append({
        "order_id": f"O{i:03}",
        "customer_id": customer["customer_id"],
        "product_id": product["product_id"],
        "quantity": random.randint(1, 5),
        "order_date": order_date.strftime("%Y-%m-%d"),
        "status": random.choice(statuses)
    })

orders_col.insert_many(orders)

print("Données insérées avec succès.")
print("Customers :", customers_col.count_documents({}))
print("Products :", products_col.count_documents({}))
print("Orders :", orders_col.count_documents({}))