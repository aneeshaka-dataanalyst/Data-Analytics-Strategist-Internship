# Data Analytics Strategist Internship — Week 1

This repository contains a revised strategic plan and a reproducible Python sales analytics demonstration.

## Files

- `Week_1_Data_Analytics_Strategic_Plan_Revised.docx` — revised report with measurable examples, data limitations, KPI definitions, governance controls and cited external evidence.
- `analytics_demo_revised.py` — expanded Python workflow for profiling, cleaning, aggregation, reconciliation and chart generation.
- `README_revised.md` — this project guide.

## Demonstration scope

The script creates 120 synthetic retail transactions dated 1 January–30 April 2026 across four products. It calculates revenue as `quantity * unit_price`, produces monthly and product summaries, and checks that aggregated revenue reconciles to transaction-level revenue.

**Important:** This is synthetic demonstration data, not real company data or actual business results. Revenue is shown in illustrative currency units. The dataset does not include customer IDs, cost of goods sold, inventory, campaign spend, discounts or returns, so it cannot support churn, gross-margin, stockout or campaign-ROI claims.

## Run

Install dependencies:

```bash
py -m pip install pandas numpy matplotlib
```

Run from the project folder:

```bash
py analytics_demo_revised.py
```

## Generated outputs

The script creates these files in `outputs/`:

- `sample_sales_data.csv`
- `cleaned_sales_data.csv`
- `monthly_revenue_summary.csv`
- `product_revenue_summary.csv`
- `data_quality_report.csv`
- `kpi_summary.csv`
- `monthly_revenue.png`

## Evidence from the deterministic sample

- Transactions: 120
- Units sold: 495
- Total revenue: 177,330 illustrative currency units
- Missing values in the generated sample: 0
- Exact duplicate rows: 0
- Monthly revenue: Jan 45,560; Feb 43,110; Mar 42,150; Apr 46,510
- Product revenue contribution: Backpack 122,550 (69.1%); Water Bottle 30,500 (17.2%); Notebook 14,280 (8.1%); Pen Set 10,000 (5.6%)

These figures are reproducible outputs of the synthetic sample only. They should not be presented as actual company performance.
