
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_online_retail.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Select valid positive sales for distribution analysis
sales = df[
    (~df["Cancelled_Invoice"]) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0)
].copy()

sales["Line_Total"] = sales["Quantity"] * sales["Price"]

# Limit extreme values for clearer visualisation
# Original data remains unchanged
plot_data = sales[
    (sales["Quantity"] <= sales["Quantity"].quantile(0.99)) &
    (sales["Price"] <= sales["Price"].quantile(0.99)) &
    (sales["Line_Total"] <= sales["Line_Total"].quantile(0.99))
]

# Histogram: Quantity
plt.figure(figsize=(9, 5))
sns.histplot(plot_data["Quantity"], bins=50, kde=True)
plt.title("Distribution of Sales Quantity")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "quantity_distribution.png")
plt.close()

# Histogram: Price
plt.figure(figsize=(9, 5))
sns.histplot(plot_data["Price"], bins=50, kde=True)
plt.title("Distribution of Unit Price")
plt.xlabel("Unit Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "price_distribution.png")
plt.close()

# Histogram: Revenue
plt.figure(figsize=(9, 5))
sns.histplot(plot_data["Line_Total"], bins=50, kde=True)
plt.title("Distribution of Line Revenue")
plt.xlabel("Line Revenue")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "revenue_distribution.png")
plt.close()

# Box plots
for column in ["Quantity", "Price", "Line_Total"]:
    plt.figure(figsize=(9, 4))
    sns.boxplot(x=plot_data[column])
    plt.title(f"Box Plot of {column}")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / f"{column.lower()}_boxplot.png")
    plt.close()

# Statistical summary
summary = sales[["Quantity", "Price", "Line_Total"]].describe()
summary.to_csv(OUTPUT_DIR / "eda_univariate_summary.csv")

print("\n--- UNIVARIATE ANALYSIS ---")
print(summary)

print("\nUnivariate analysis completed!")
print("Histograms, box plots and summary saved in outputs.")
