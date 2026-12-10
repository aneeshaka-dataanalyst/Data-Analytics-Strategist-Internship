
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Set project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_online_retail.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Prepare invoice dates
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")

# Select valid sales records
sales = df[
    (~df["Cancelled_Invoice"]) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

sales["Line_Total"] = sales["Quantity"] * sales["Price"]

# Country revenue analysis
country_revenue = (
    sales.groupby("Country")["Line_Total"]
    .sum()
    .sort_values(ascending=False)
)

# Customer spending analysis
customer_revenue = (
    sales.dropna(subset=["Customer ID"])
    .groupby("Customer ID")["Line_Total"]
    .sum()
    .sort_values(ascending=False)
)

# Top 10 countries chart
plt.figure(figsize=(12, 6))
country_revenue.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "eda_top_countries_revenue.png", dpi=300)
plt.close()

# Top 10 customers chart
plt.figure(figsize=(12, 6))
customer_revenue.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Customer ID")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "eda_top_customers_revenue.png", dpi=300)
plt.close()

# Save country summary
country_summary = country_revenue.reset_index()
country_summary.columns = ["Country", "Total_Revenue"]
country_summary.to_csv(
    OUTPUT_DIR / "eda_country_revenue_summary.csv",
    index=False
)

# Save customer summary
customer_summary = customer_revenue.reset_index()
customer_summary.columns = ["Customer_ID", "Total_Revenue"]
customer_summary.to_csv(
    OUTPUT_DIR / "eda_customer_revenue_summary.csv",
    index=False
)

# Display results
print("\n--- TOP 10 COUNTRIES BY REVENUE ---")
print(country_revenue.head(10).round(2))

print("\n--- TOP 10 CUSTOMERS BY REVENUE ---")
print(customer_revenue.head(10).round(2))

print("\nCustomer and country analysis completed!")
