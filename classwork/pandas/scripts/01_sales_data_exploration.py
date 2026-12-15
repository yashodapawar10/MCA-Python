from pathlib import Path
import pandas as pd

# Read the sales dataset
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "sales.csv"
df = pd.read_csv(file_path)

# Calculate revenue for each order
df["Revenue"] = df["Quantity"] * df["Price"]

# Explore the dataset
print("Complete dataset:")
print(df)

print("\nFirst five records:")
print(df.head())

print("\nLast five records:")
print(df.tail())

print("\nRows and columns:")
print(df.shape)

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe())

print("\nUnique categories:")
print(df["Category"].unique())

print("\nNumber of orders in each category:")
print(df["Category"].value_counts())

# Filter products with price greater than 100
expensive_products = df[df["Price"] > 100]
print("\nProducts costing more than 100:")
print(expensive_products)

# Filter electronics products with price greater than 50
result = df[(df["Category"] == "Electronics") & (df["Price"] > 50)]
print("\nElectronics products costing more than 50:")
print(result)

# Sort by price in descending order
sorted_df = df.sort_values(by="Price", ascending=False)
print("\nProducts sorted by price:")
print(sorted_df)

# Sort by category, then by price in descending order
sort_df = df.sort_values(
    by=["Category", "Price"],
    ascending=[True, False]
)
print("\nProducts sorted by category and price:")
print(sort_df)
