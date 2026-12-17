from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Read sales dataset
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "sales.csv"
df = pd.read_csv(file_path)

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Bar chart - Product revenue
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product wise Revenue"
)

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

#histogram-distribution of temperature
