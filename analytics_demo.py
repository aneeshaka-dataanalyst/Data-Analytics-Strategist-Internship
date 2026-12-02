"""
Week 1 - Data Analytics Strategist
Illustrative Python sales analytics demonstration.

This script creates a small synthetic sales dataset, performs basic data
quality checks, calculates revenue, summarizes monthly performance, and
creates a chart. It does not use real customer or company data.

Requirements:
    pip install pandas numpy matplotlib

Run:
    python analytics_demo.py
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def create_sample_data() -> pd.DataFrame:
    """Create reproducible synthetic retail transactions."""
    rng = np.random.default_rng(42)
    dates = pd.date_range("2026-01-01", periods=120, freq="D")
    products = ["Notebook", "Pen Set", "Backpack", "Water Bottle"]
    rows = []

    for i, date in enumerate(dates):
        quantity = int(rng.integers(1, 8))
        product = products[i % len(products)]
        unit_price = {
            "Notebook": 120,
            "Pen Set": 80,
            "Backpack": 950,
            "Water Bottle": 250,
        }[product]
        rows.append({
            "order_id": f"ORD-{i+1:04d}",
            "order_date": date,
            "product": product,
            "quantity": quantity,
            "unit_price": unit_price,
        })

    return pd.DataFrame(rows)


def analyze_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Validate basic fields and calculate monthly revenue."""
    required = {"order_id", "order_date", "product", "quantity", "unit_price"}
    missing_columns = required - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    print("\n--- DATA QUALITY SUMMARY ---")
    print(f"Rows before duplicate removal: {len(df)}")
    print("Missing values by column:")
    print(df.isna().sum())
    print(f"Duplicate rows: {df.duplicated().sum()}")

    df = df.drop_duplicates()
    df = df.dropna(subset=["order_date", "quantity", "unit_price"])
    df = df[(df["quantity"] >= 0) & (df["unit_price"] >= 0)]
    df["revenue"] = df["quantity"] * df["unit_price"]

    monthly = (
        df.set_index("order_date")
          .resample("MS")["revenue"]
          .sum()
          .reset_index()
    )
    return monthly


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    sales = create_sample_data()
    sales.to_csv(output_dir / "sample_sales_data.csv", index=False)

    monthly = analyze_sales(sales)
    monthly.to_csv(output_dir / "monthly_revenue_summary.csv", index=False)

    print("\n--- MONTHLY REVENUE ---")
    print(monthly.to_string(index=False))

    plt.figure(figsize=(9, 5))
    plt.plot(monthly["order_date"], monthly["revenue"], marker="o")
    plt.title("Monthly Revenue (Synthetic Sample Data)")
    plt.xlabel("Month")
    plt.ylabel("Revenue (illustrative currency units)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    chart_path = output_dir / "monthly_revenue.png"
    plt.savefig(chart_path, dpi=150)
    print(f"\nSaved chart to: {chart_path}")
    print("Note: This is a demonstration using synthetic data, not real business results.")


if __name__ == "__main__":
    main()
