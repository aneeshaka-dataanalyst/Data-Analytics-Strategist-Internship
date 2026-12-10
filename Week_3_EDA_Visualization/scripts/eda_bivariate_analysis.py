
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_online_retail.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Select eligible completed sales
sales = df[
    (~df["Cancelled_Invoice"]) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

sales["Line_Total"] = sales["Quantity"] * sales["Price"]

# Scatter plots use a sample for readability
sample = sales.sample(
    n=min(10000, len(sales)),
    random_state=42
)

# Quantity vs Revenue
plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=sample,
    x="Quantity",
    y="Line_Total",
    alpha=0.4
)
plt.title("Quantity vs Line Revenue")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "quantity_vs_revenue.png")
plt.close()

# Price vs Revenue
plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=sample,
    x="Price",
    y="Line_Total",
    alpha=0.4
)
plt.title("Unit Price vs Line Revenue")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "price_vs_revenue.png")
plt.close()

# Country revenue
country_revenue = (
    sales.groupby("Country")["Line_Total"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
country_revenue.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "country_revenue_eda.png")
plt.close()

# Top 10 products
product_revenue = (
    sales.groupby("Description")["Line_Total"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
product_revenue.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_products_eda.png")
plt.close()

# Correlation heatmap
numeric_data = sales[
    ["Quantity", "Price", "Line_Total"]
]

correlation = numeric_data.corr()

plt.figure(figsize=(7, 5))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "correlation_heatmap.png")
plt.close()

# Save correlation values
correlation.to_csv(
    OUTPUT_DIR / "eda_correlation_matrix.csv"
)

print("\n--- CORRELATION MATRIX ---")
print(correlation)

print("\nBivariate analysis completed!")
