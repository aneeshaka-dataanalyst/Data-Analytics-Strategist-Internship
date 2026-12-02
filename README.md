# Data Analytics Strategist - Week 1

This repository contains the Week 1 strategic plan and a small Python demonstration.

## Contents

- `Week_1_Data_Analytics_Strategic_Plan.docx` - strategic plan report.
- `analytics_demo.py` - reproducible Python demonstration using synthetic retail sales data.
- `README.md` - project overview and run instructions.

## Demonstration

The Python script:
1. Creates synthetic retail transaction data.
2. Checks required columns, missing values and duplicate rows.
3. Cleans basic invalid records.
4. Calculates revenue from quantity multiplied by unit price.
5. Aggregates revenue by month.
6. Saves CSV outputs and a chart in an `outputs/` folder.

**Important:** The data is synthetic and illustrative. It does not represent a real company or actual internship results.

## Requirements

Python 3.9 or later is recommended.

Install the required packages:

```bash
pip install pandas numpy matplotlib
```

Run the script:

```bash
python analytics_demo.py
```

The script creates:
- `outputs/sample_sales_data.csv`
- `outputs/monthly_revenue_summary.csv`
- `outputs/monthly_revenue.png`

## Strategic context

The Week 1 report proposes a broader analytics strategy covering business objectives, data governance, data acquisition and preparation, exploratory analysis, KPIs, risk mitigation, implementation planning and expected outcomes.
