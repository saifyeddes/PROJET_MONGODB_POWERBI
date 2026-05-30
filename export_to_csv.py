from pymongo import MongoClient
import pandas as pd

# Connexion à MongoDB local
client = MongoClient("mongodb://localhost:27017")

# Base de données
db = client["shop_dashboard"]

# Lire les collections
customers = list(db["customers"].find({}, {"_id": 0}))
products = list(db["products"].find({}, {"_id": 0}))
orders = list(db["orders"].find({}, {"_id": 0}))

# Convertir en DataFrames
df_customers = pd.DataFrame(customers)
df_products = pd.DataFrame(products)
df_orders = pd.DataFrame(orders)

# Exporter en CSV
df_customers.to_csv("customers.csv", index=False, encoding="utf-8-sig")
df_products.to_csv("products.csv", index=False, encoding="utf-8-sig")
df_orders.to_csv("orders.csv", index=False, encoding="utf-8-sig")

print("Export terminé avec succès.")
print("customers.csv créé")
print("products.csv créé")
print("orders.csv créé")