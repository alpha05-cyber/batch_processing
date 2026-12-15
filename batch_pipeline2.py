import requests
import pandas as pd
from sqlalchemy import create_engine, text


print("Starting Batch Pipeline...")

url = "https://fakestoreapi.com/products"


response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

df = pd.DataFrame(data)

print("Data Ingestion Completed!")

df = df[["id", "title", "price", "category"]].copy()

df = df.drop_duplicates(subset=["id"])
df = df.dropna()

df["price"] = pd.to_numeric(
    df["price"], errors="coerce"
)

df = df.dropna(subset=["price"])

df["discounted_price"] = (
    df["price"] * 0.90
).round(2)

print("Data Transformation Completed!")



engine = create_engine("sqlite:///batch_processing.db")

print("Database Connected Successfully!")


df.to_sql(
    "products",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data Stored in SQL Database!")



with engine.connect() as connection:
    result = pd.read_sql(
        text("SELECT * FROM products"),
        connection
    )

print("\nData Retrieved From SQL:")
print(result)



result.to_excel(
    "processed_products.xlsx",
    index=False
)

print("Data Exported to Excel!")

print("Total Products:", len(result))

engine.dispose()

print("Batch Processing Completed Successfully!")