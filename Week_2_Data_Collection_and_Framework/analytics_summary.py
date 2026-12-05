
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/cleaned_online_retail.csv",
    parse_dates=["InvoiceDate"]
)

os.makedirs("outputs", exist_ok=True)

# Select ordinary positive-value sales
sales = df[
    (~df["Cancelled_Invoice"]) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

# Calculate revenue
sales["Revenue"] = sales["Quantity"] * sales["Price"]

# ---------------------------------
# 1. MONTHLY REVENUE SUMMARY
# ---------------------------------

sales["Month"] = (
    sales["InvoiceDate"].dt.to_period("M").astype(str)
)

monthly = (
    sales.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
)

monthly.to_csv(
    "outputs/monthly_revenue_summary.csv",
    index=False
)

# ---------------------------------
# 2. TOP 10 PRODUCTS
# ---------------------------------

products = (
    sales.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

products.to_csv(
    "outputs/top_10_products.csv",
    index=False
)

# ---------------------------------
# 3. COUNTRY-WISE REVENUE
# ---------------------------------

countries = (
    sales.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

countries.to_csv(
    "outputs/country_revenue_summary.csv",
    index=False
)

# ---------------------------------
# 4. IQR OUTLIER ANALYSIS
# ---------------------------------

q1 = sales["Revenue"].quantile(0.25)
q3 = sales["Revenue"].quantile(0.75)

iqr = q3 - q1

lower_limit = max(0, q1 - 1.5 * iqr)
upper_limit = q3 + 1.5 * iqr

sales["Revenue_Outlier"] = (
    (sales["Revenue"] < lower_limit) |
    (sales["Revenue"] > upper_limit)
)

outlier_count = int(sales["Revenue_Outlier"].sum())

outlier_report = pd.DataFrame({
    "Metric": [
        "Eligible sales records",
        "Revenue Q1",
        "Revenue Q3",
        "IQR",
        "Lower limit",
        "Upper limit",
        "Potential revenue outliers"
    ],
    "Value": [
        len(sales),
        q1,
        q3,
        iqr,
        lower_limit,
        upper_limit,
        outlier_count
    ]
})

outlier_report.to_csv(
    "outputs/revenue_outlier_report.csv",
    index=False
)

# ---------------------------------
# 5. MONTHLY REVENUE CHART
# ---------------------------------

plt.figure(figsize=(12, 6))

plt.plot(
    monthly["Month"],
    monthly["Revenue"],
    marker="o"
)

plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/monthly_revenue.png")
plt.close()

# ---------------------------------
# 6. TOP 10 PRODUCTS CHART
# ---------------------------------

plt.figure(figsize=(12, 7))

plt.barh(
    products["Description"],
    products["Revenue"]
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")

plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("outputs/top_10_products.png")
plt.close()

# ---------------------------------
# 7. DISPLAY RESULTS
# ---------------------------------

print("\n--- SALES ANALYSIS SUMMARY ---")
print("Eligible sales records:", len(sales))
print("Total revenue:", round(sales["Revenue"].sum(), 2))

print("\n--- MONTHLY REVENUE ---")
print(monthly.to_string(index=False))

print("\n--- TOP 10 PRODUCTS ---")
print(products.to_string(index=False))

print("\n--- COUNTRY REVENUE (TOP 10) ---")
print(countries.head(10).to_string(index=False))

print("\n--- REVENUE OUTLIER ANALYSIS ---")
print(outlier_report.to_string(index=False))

print("\n--- ANALYSIS COMPLETED ---")
