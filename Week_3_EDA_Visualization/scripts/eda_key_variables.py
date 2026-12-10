
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_online_retail.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

df = pd.read_csv(DATA_PATH)

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

# Define key variables
key_variables = [
    "Invoice",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "Price",
    "Customer ID",
    "Country",
    "Line_Total"
]

# Select important columns
eda_df = df[key_variables]

print("\n--- KEY VARIABLES ---")
print(eda_df.head())

print("\n--- NUMERICAL VARIABLES ---")
print(eda_df.select_dtypes(include="number").describe())

print("\n--- CATEGORICAL VARIABLES ---")
for column in ["Country", "Description", "StockCode"]:
    print(f"\n{column}:")
    print("Unique values:", eda_df[column].nunique())
    print(eda_df[column].value_counts().head(5))

# Save key variable summary
variable_summary = pd.DataFrame({
    "Variable": key_variables,
    "Data_Type": [eda_df[col].dtype for col in key_variables],
    "Unique_Values": [eda_df[col].nunique() for col in key_variables],
    "Missing_Values": [eda_df[col].isnull().sum() for col in key_variables]
})

variable_summary.to_csv(
    OUTPUT_DIR / "eda_key_variable_summary.csv",
    index=False
)

print("\nKey variable analysis completed!")
