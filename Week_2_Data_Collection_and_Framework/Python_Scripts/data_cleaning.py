


import pandas as pd
import os

# ---------------------------------------
# 1. LOAD AND COMBINE RAW DATA
# ---------------------------------------

file_path = os.path.join(
    "data", "raw", "online_retail_II.xlsx"
)

df1 = pd.read_excel(
    file_path, sheet_name="Year 2009-2010"
)

df2 = pd.read_excel(
    file_path, sheet_name="Year 2010-2011"
)

df = pd.concat([df1, df2], ignore_index=True)

rows_before = len(df)
duplicates = int(df.duplicated().sum())

print("Original rows:", rows_before)
print("Exact duplicate rows:", duplicates)

# ---------------------------------------
# 2. REMOVE EXACT DUPLICATES
# ---------------------------------------

df = df.drop_duplicates().copy()

# ---------------------------------------
# 3. STANDARDIZE DATA TYPES AND TEXT
# ---------------------------------------

df["Invoice"] = df["Invoice"].astype("string").str.strip()
df["StockCode"] = df["StockCode"].astype("string").str.strip()

df["Description"] = (
    df["Description"].astype("string").str.strip()
)

df["Country"] = df["Country"].astype("string").str.strip()

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["Price"] = pd.to_numeric(
    df["Price"], errors="coerce"
)

df["Customer ID"] = pd.to_numeric(
    df["Customer ID"], errors="coerce"
).astype("Int64")

# ---------------------------------------
# 4. CREATE DATA QUALITY FLAGS
# ---------------------------------------

df["Missing_Description"] = df["Description"].isna()

df["Missing_Customer_ID"] = df["Customer ID"].isna()

df["Cancelled_Invoice"] = (
    df["Invoice"].str.startswith("C", na=False)
)

df["Negative_Quantity"] = df["Quantity"] < 0

df["Zero_Price"] = df["Price"] == 0

df["Negative_Price"] = df["Price"] < 0

# ---------------------------------------
# 5. CALCULATE TRANSACTION REVENUE
# ---------------------------------------

df["Line_Total"] = df["Quantity"] * df["Price"]

# ---------------------------------------
# 6. CREATE OUTPUT FOLDER
# ---------------------------------------

os.makedirs("data/processed", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# Save cleaned master dataset.
# Unusual records are retained with flags.

output_file = "data/processed/cleaned_online_retail.csv"

df.to_csv(output_file, index=False)

# ---------------------------------------
# 7. GENERATE DATA QUALITY REPORT
# ---------------------------------------

quality_report = pd.DataFrame({
    "Metric": [
        "Original row count",
        "Exact duplicate rows removed",
        "Rows after duplicate removal",
        "Missing descriptions",
        "Missing customer IDs",
        "Cancelled invoice records",
        "Negative quantity records",
        "Zero price records",
        "Negative price records",
        "Missing invoice dates"
    ],
    "Value": [
        rows_before,
        duplicates,
        len(df),
        int(df["Missing_Description"].sum()),
        int(df["Missing_Customer_ID"].sum()),
        int(df["Cancelled_Invoice"].sum()),
        int(df["Negative_Quantity"].sum()),
        int(df["Zero_Price"].sum()),
        int(df["Negative_Price"].sum()),
        int(df["InvoiceDate"].isna().sum())
    ]
})

quality_report.to_csv(
    "outputs/data_quality_report.csv",
    index=False
)

# ---------------------------------------
# 8. DISPLAY RESULTS
# ---------------------------------------

print("\n--- CLEANING SUMMARY ---")
print("Rows before cleaning:", rows_before)
print("Duplicates removed:", duplicates)
print("Rows after cleaning:", len(df))

print("\n--- QUALITY REPORT ---")
print(quality_report.to_string(index=False))

print("\nCleaned dataset saved to:", output_file)
print("Quality report saved to: outputs/data_quality_report.csv")

print("\n--- DATA CLEANING COMPLETED ---")
