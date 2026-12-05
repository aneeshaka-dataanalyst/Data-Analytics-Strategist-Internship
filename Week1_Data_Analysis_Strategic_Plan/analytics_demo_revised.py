"""
Week 1 - Data Analytics Strategist
Revised, reproducible retail sales analytics workflow.

IMPORTANT:
- The dataset is synthetic and created for demonstration.
- It is not real company, customer, or internship business data.
- Revenue is expressed in illustrative currency units (not a named currency).

Install:
    py -m pip install pandas numpy matplotlib

Run from the project folder:
    py analytics_demo_revised.py

Outputs are written to ./outputs:
    sample_sales_data.csv
    cleaned_sales_data.csv
    monthly_revenue_summary.csv
    product_revenue_summary.csv
    data_quality_report.csv
    kpi_summary.csv
    monthly_revenue.png
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


OUTPUT_DIR = Path("outputs")
RANDOM_SEED = 42


def create_sample_data() -> pd.DataFrame:
    """Create 120 reproducible daily transactions across four products."""
    rng = np.random.default_rng(RANDOM_SEED)
    dates = pd.date_range("2026-01-01", periods=120, freq="D")
    products = ["Notebook", "Pen Set", "Backpack", "Water Bottle"]
    prices = {
        "Notebook": 120,
        "Pen Set": 80,
        "Backpack": 950,
        "Water Bottle": 250,
    }

    records = []
    for i, order_date in enumerate(dates):
        product = products[i % len(products)]
        records.append(
            {
                "order_id": f"ORD-{i + 1:04d}",
                "order_date": order_date,
                "product": product,
                "quantity": int(rng.integers(1, 8)),
                "unit_price": prices[product],
            }
        )
    return pd.DataFrame(records)


def validate_and_clean(raw: pd.DataFrame):
    """Validate schema, profile quality, apply documented cleaning rules."""
    required = ["order_id", "order_date", "product", "quantity", "unit_price"]
    missing_columns = sorted(set(required) - set(raw.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    df = raw.copy()
    df.columns = df.columns.str.strip().str.lower()
    df["order_id"] = df["order_id"].astype("string").str.strip()
    df["product"] = df["product"].astype("string").str.strip()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    quality = {
        "rows_received": len(df),
        "missing_cells_before_cleaning": int(df.isna().sum().sum()),
        "duplicate_full_rows": int(df.duplicated().sum()),
        "duplicate_order_ids": int(df["order_id"].duplicated().sum()),
        "invalid_dates": int(df["order_date"].isna().sum()),
        "invalid_or_missing_quantities": int(
            (df["quantity"].isna() | (df["quantity"] <= 0)).sum()
        ),
        "invalid_or_missing_unit_prices": int(
            (df["unit_price"].isna() | (df["unit_price"] < 0)).sum()
        ),
        "blank_order_ids": int(df["order_id"].isna().sum() + (df["order_id"] == "").sum()),
        "blank_product_names": int(df["product"].isna().sum() + (df["product"] == "").sum()),
    }

    # Cleaning policy: remove exact duplicates; keep the first occurrence of an order ID;
    # remove records missing key fields or containing invalid dates/quantities/prices.
    cleaned = df.drop_duplicates().drop_duplicates(subset=["order_id"], keep="first")
    cleaned = cleaned.dropna(subset=required)
    cleaned = cleaned[
        (cleaned["order_id"] != "")
        & (cleaned["product"] != "")
        & (cleaned["quantity"] > 0)
        & (cleaned["unit_price"] >= 0)
    ].copy()

    cleaned["quantity"] = cleaned["quantity"].astype(int)
    cleaned["revenue"] = cleaned["quantity"] * cleaned["unit_price"]

    quality["rows_after_cleaning"] = len(cleaned)
    quality["rows_removed"] = quality["rows_received"] - len(cleaned)
    quality["missing_cells_after_cleaning"] = int(cleaned[required].isna().sum().sum())
    quality["duplicate_order_ids_after_cleaning"] = int(
        cleaned["order_id"].duplicated().sum()
    )

    if cleaned.empty:
        raise ValueError("No valid records remain after cleaning.")
    if (cleaned["revenue"] < 0).any():
        raise ValueError("Negative revenue detected; review the source and business rules.")

    return cleaned, pd.DataFrame(
        [{"quality_check": key, "result": value} for key, value in quality.items()]
    )


def build_summaries(cleaned: pd.DataFrame):
    """Build monthly, product, and overall KPI summaries."""
    monthly = (
        cleaned.set_index("order_date")
        .resample("MS")
        .agg(
            revenue=("revenue", "sum"),
            orders=("order_id", "nunique"),
            units_sold=("quantity", "sum"),
        )
        .reset_index()
    )
    monthly["average_order_value"] = monthly["revenue"] / monthly["orders"]
    monthly["mom_revenue_change_pct"] = monthly["revenue"].pct_change() * 100

    product = (
        cleaned.groupby("product", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            units_sold=("quantity", "sum"),
            revenue=("revenue", "sum"),
        )
        .sort_values("revenue", ascending=False)
    )
    product["revenue_share_pct"] = product["revenue"] / cleaned["revenue"].sum() * 100

    total_revenue = float(cleaned["revenue"].sum())
    total_orders = int(cleaned["order_id"].nunique())
    kpis = [
        ("Total revenue", total_revenue, "Illustrative currency units"),
        ("Unique orders", total_orders, "Orders"),
        ("Units sold", int(cleaned["quantity"].sum()), "Units"),
        ("Average order value", total_revenue / total_orders, "Illustrative currency units per order"),
        ("Average monthly revenue", float(monthly["revenue"].mean()), "Illustrative currency units"),
        ("Number of months", int(len(monthly)), "Months"),
    ]
    kpi_df = pd.DataFrame(kpis, columns=["kpi", "value", "unit"])

    # Reconciliation check: monthly aggregation must equal transaction-level revenue.
    if not np.isclose(monthly["revenue"].sum(), total_revenue):
        raise AssertionError("Monthly revenue does not reconcile to transaction revenue.")
    if product["revenue"].sum() != total_revenue:
        raise AssertionError("Product revenue does not reconcile to transaction revenue.")

    return monthly, product, kpi_df


def save_chart(monthly: pd.DataFrame) -> None:
    plt.figure(figsize=(9, 5))
    plt.plot(monthly["order_date"], monthly["revenue"], marker="o", linewidth=2)
    plt.title("Monthly Revenue — Synthetic Retail Transactions")
    plt.xlabel("Month")
    plt.ylabel("Revenue (illustrative currency units)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_revenue.png", dpi=160)
    plt.close()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    raw = create_sample_data()
    raw.to_csv(OUTPUT_DIR / "sample_sales_data.csv", index=False)

    cleaned, quality = validate_and_clean(raw)
    monthly, product, kpis = build_summaries(cleaned)

    cleaned.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)
    monthly.to_csv(OUTPUT_DIR / "monthly_revenue_summary.csv", index=False)
    product.to_csv(OUTPUT_DIR / "product_revenue_summary.csv", index=False)
    quality.to_csv(OUTPUT_DIR / "data_quality_report.csv", index=False)
    kpis.to_csv(OUTPUT_DIR / "kpi_summary.csv", index=False)
    save_chart(monthly)

    print("\n--- DATA QUALITY REPORT ---")
    print(quality.to_string(index=False))
    print("\n--- MONTHLY PERFORMANCE ---")
    print(monthly.round(2).to_string(index=False))
    print("\n--- PRODUCT CONTRIBUTION ---")
    print(product.round(2).to_string(index=False))
    print("\n--- OVERALL KPIs ---")
    print(kpis.to_string(index=False))
    print(f"\nOutputs saved in: {OUTPUT_DIR.resolve()}")
    print("NOTE: All results are based on synthetic demonstration data.")


if __name__ == "__main__":
    main()
