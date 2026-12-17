from pathlib import Path
import pandas as pd

# Read the sales dataset
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "sales.csv"
df = pd.read_csv(file_path)

# Calculate revenue for each order
df["Revenue"] = df["Quantity"] * df["Price"]

# Calculate revenue category-wise
category_sales = df.groupby("Category")["Revenue"].sum()
print("Revenue by category:")
print(category_sales)

# Calculate total quantity sold category-wise
category_qty = df.groupby("Category")["Quantity"].sum()
print("\nQuantity sold by category:")
print(category_qty)

# Calculate multiple aggregate values
category_report = df.groupby("Category").agg(
    Total_orders=("OrderID", "count"),
    Total_quantity=("Quantity", "sum"),
    Total_revenue=("Revenue", "sum"),
    Average_order_revenue=("Revenue", "mean"),
    Average_unit_price=("Price", "mean")
)

print("\nCategory-wise report:")
print(category_report.round(2))

# Overall sales summary
print("\nOverall sales summary:")
print("Total Revenue:", round(df["Revenue"].sum(), 2))
print("Total Quantity Sold:", df["Quantity"].sum())
print("Average Revenue per Order:", round(df["Revenue"].mean(), 2))
print("Highest Order Revenue:", round(df["Revenue"].max(), 2))
print("Lowest Order Revenue:", round(df["Revenue"].min(), 2))
print("Total Orders:", df["OrderID"].count())

