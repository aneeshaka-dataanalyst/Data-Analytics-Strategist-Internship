

import pandas as pd
import os

file_path = os.path.join(
    "data", "raw", "online_retail_II.xlsx"
)

# Load and combine both worksheets
df1 = pd.read_excel(
    file_path, sheet_name="Year 2009-2010"
)

df2 = pd.read_excel(
    file_path, sheet_name="Year 2010-2011"
)

df = pd.concat([df1, df2], ignore_index=True)

# Investigate unusual values
print("\n--- ADDITIONAL DATA QUALITY ANALYSIS ---")

print("\nNegative quantities:")
print((df["Quantity"] < 0).sum())

print("\nZero quantities:")
print((df["Quantity"] == 0).sum())

print("\nNegative prices:")
print((df["Price"] < 0).sum())

print("\nZero prices:")
print((df["Price"] == 0).sum())

# Identify cancelled invoices
cancelled = df["Invoice"].astype(str).str.startswith("C")

print("\nCancelled invoice records:")
print(cancelled.sum())

print("\nMissing customer IDs:")
print(df["Customer ID"].isna().sum())

print("\nMissing descriptions:")
print(df["Description"].isna().sum())

print("\n--- INVESTIGATION COMPLETED ---")
