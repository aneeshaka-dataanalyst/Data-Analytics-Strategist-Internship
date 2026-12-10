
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


import pandas as pd
from pathlib import Path

# Define project folders
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_online_retail.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
print("Loading Online Retail II dataset...")

df = pd.read_csv(DATA_PATH)

# Basic dataset information
print("\n--- DATASET OVERVIEW ---")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])
print("\nColumn names:")
print(df.columns.tolist())

# Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print("Duplicate rows:", df.duplicated().sum())

# Descriptive statistics
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all").to_string())

# Unique values
print("\n--- UNIQUE VALUES ---")
print(df.nunique())

# Save numerical summary
summary = df.describe().T
summary.to_csv(OUTPUT_DIR / "eda_descriptive_statistics.csv")

# Save missing-value summary
missing = df.isnull().sum().reset_index()
missing.columns = ["Column", "Missing_Values"]
missing.to_csv(OUTPUT_DIR / "eda_missing_values.csv", index=False)

print("\nSummary files saved successfully!")
print("EDA dataset inspection completed.")
