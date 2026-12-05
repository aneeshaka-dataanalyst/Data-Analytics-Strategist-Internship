
import pandas as pd
import os

# Define the raw dataset location
file_path = os.path.join(
    "data", "raw", "online_retail_II.xlsx"
)

# Load both worksheets
sheet_1 = pd.read_excel(
    file_path, sheet_name="Year 2009-2010"
)

sheet_2 = pd.read_excel(
    file_path, sheet_name="Year 2010-2011"
)

# Combine both worksheets
df = pd.concat(
    [sheet_1, sheet_2],
    ignore_index=True
)

# Display dataset information
print("\n--- DATASET OVERVIEW ---")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\n--- INSPECTION COMPLETED ---")
