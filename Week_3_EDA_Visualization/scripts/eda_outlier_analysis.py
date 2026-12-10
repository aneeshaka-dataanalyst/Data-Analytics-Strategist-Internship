
import pandas as pd
import numpy as np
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

# Variables for outlier analysis
variables = ["Quantity", "Price", "Line_Total"]

results = []

for column in variables:

    Q1 = sales[column].quantile(0.25)
    Q3 = sales[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = max(0, Q1 - 1.5 * IQR)
    upper_limit = Q3 + 1.5 * IQR

    iqr_outliers = (
        (sales[column] < lower_limit) |
        (sales[column] > upper_limit)
    )

    mean = sales[column].mean()
    std = sales[column].std()

    z_scores = (sales[column] - mean) / std

    z_outliers = z_scores.abs() > 3

    results.append({
        "Variable": column,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "Lower_Limit": lower_limit,
        "Upper_Limit": upper_limit,
        "IQR_Outliers": int(iqr_outliers.sum()),
        "Z_Score_Outliers": int(z_outliers.sum())
    })

    # Box plot using a sample for readability
    sample = sales[column].sample(
        n=min(10000, len(sales)),
        random_state=42
    )

    plt.figure(figsize=(9, 4))
    sns.boxplot(x=sample)
    plt.title(f"Outlier Detection - {column}")
    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / f"{column.lower()}_outlier_boxplot.png"
    )
    plt.close()

# Save results
outlier_report = pd.DataFrame(results)

outlier_report.to_csv(
    OUTPUT_DIR / "eda_outlier_report.csv",
    index=False
)

print("\n--- OUTLIER ANALYSIS REPORT ---")
print(outlier_report.to_string(index=False))

print("\nOutlier analysis completed!")
