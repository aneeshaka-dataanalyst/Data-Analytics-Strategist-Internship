
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_online_retail.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Convert date column
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

# Select eligible sales
sales = df[
    (~df["Cancelled_Invoice"]) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

# Calculate revenue
sales["Line_Total"] = sales["Quantity"] * sales["Price"]

# Extract month and year
sales["YearMonth"] = sales["InvoiceDate"].dt.to_period("M")
sales["Year"] = sales["InvoiceDate"].dt.year

# Monthly revenue
monthly_revenue = (
    sales.groupby("YearMonth")["Line_Total"]
    .sum()
)

# Monthly transaction volume
monthly_transactions = (
    sales.groupby("YearMonth")["Invoice"]
    .nunique()
)

# Yearly revenue
yearly_revenue = (
    sales.groupby("Year")["Line_Total"]
    .sum()
)

# Monthly revenue chart
plt.figure(figsize=(12, 5))
monthly_revenue.index = monthly_revenue.index.astype(str)
monthly_revenue.plot(marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "eda_monthly_revenue_trend.png")
plt.close()

# Yearly revenue chart
plt.figure(figsize=(8, 5))
yearly_revenue.plot(kind="bar")
plt.title("Year-wise Revenue Comparison")
plt.xlabel("Year")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "eda_yearly_revenue.png")
plt.close()

# Monthly transactions chart
plt.figure(figsize=(12, 5))
monthly_transactions.index = monthly_transactions.index.astype(str)
monthly_transactions.plot(marker="o")
plt.title("Monthly Transaction Volume")
plt.xlabel("Month")
plt.ylabel("Number of Invoices")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "eda_monthly_transactions.png")
plt.close()

# Save monthly summary
monthly_summary = pd.DataFrame({
    "Monthly_Revenue": monthly_revenue,
    "Unique_Invoices": monthly_transactions
})

monthly_summary.to_csv(
    OUTPUT_DIR / "eda_monthly_summary.csv"
)

# Save yearly summary
yearly_revenue.to_csv(
    OUTPUT_DIR / "eda_yearly_revenue_summary.csv"
)

print("\n--- MONTHLY REVENUE ---")
print(monthly_revenue)

print("\n--- YEARLY REVENUE ---")
print(yearly_revenue)

print("\nTime-series analysis completed!")
