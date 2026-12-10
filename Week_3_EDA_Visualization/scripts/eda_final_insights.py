
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_online_retail.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load data
df = pd.read_csv(DATA_PATH)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")

# Select valid sales
sales = df[
    (~df["Cancelled_Invoice"]) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

sales["Line_Total"] = sales["Quantity"] * sales["Price"]

# Calculate key metrics
total_records = len(df)
valid_sales_records = len(sales)
total_revenue = sales["Line_Total"].sum()
unique_customers = sales["Customer ID"].nunique()
unique_countries = sales["Country"].nunique()
unique_products = sales["StockCode"].nunique()

average_order_value = (
    total_revenue / sales["Invoice"].nunique()
)

top_country = (
    sales.groupby("Country")["Line_Total"]
    .sum()
    .idxmax()
)

top_country_revenue = (
    sales.groupby("Country")["Line_Total"]
    .sum()
    .max()
)

top_customer = (
    sales.dropna(subset=["Customer ID"])
    .groupby("Customer ID")["Line_Total"]
    .sum()
    .idxmax()
)

top_customer_revenue = (
    sales.dropna(subset=["Customer ID"])
    .groupby("Customer ID")["Line_Total"]
    .sum()
    .max()
)

monthly_revenue = (
    sales.groupby(sales["InvoiceDate"].dt.to_period("M"))["Line_Total"]
    .sum()
)

peak_month = monthly_revenue.idxmax()
peak_month_revenue = monthly_revenue.max()

# Create final insights report
insights = [
    ["Total dataset records", total_records],
    ["Eligible sales records", valid_sales_records],
    ["Total revenue (GBP)", round(total_revenue, 2)],
    ["Unique customers", unique_customers],
    ["Unique countries", unique_countries],
    ["Unique products", unique_products],
    ["Average revenue per invoice (GBP)", round(average_order_value, 2)],
    ["Top revenue country", top_country],
    ["Top country revenue (GBP)", round(top_country_revenue, 2)],
    ["Top customer ID", top_customer],
    ["Top customer revenue (GBP)", round(top_customer_revenue, 2)],
    ["Peak revenue month", str(peak_month)],
    ["Peak monthly revenue (GBP)", round(peak_month_revenue, 2)]
]

insights_df = pd.DataFrame(
    insights,
    columns=["EDA_Metric", "Result"]
)

insights_df.to_csv(
    OUTPUT_DIR / "eda_final_insights_report.csv",
    index=False
)

# Display report
print("\n--- FINAL EDA INSIGHTS REPORT ---")
print(insights_df.to_string(index=False))

print("\nFinal EDA insights report generated successfully!")
