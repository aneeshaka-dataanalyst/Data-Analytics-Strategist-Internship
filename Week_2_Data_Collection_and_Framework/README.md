# 🧹 Week 2 – Data Collection and Cleaning Framework

## 📌 Project Overview

This project focuses on designing and implementing a structured data collection and cleaning framework using Python.

The **UCI Online Retail II dataset** is used to demonstrate how raw transaction data can be extracted, inspected, cleaned, validated, and prepared for further analysis.

The project uses Pandas, NumPy, OpenPyXL, and Matplotlib to perform data quality checks, remove exact duplicates, identify unusual records, generate reports, and analyse sales performance.

## 🎯 Objectives

- Understand the characteristics of a real-world retail dataset.
- Extract and combine data from multiple Excel worksheets.
- Identify missing values and duplicate records.
- Detect inconsistent and unusual transaction values.
- Apply appropriate data cleaning techniques.
- Create a reusable Python-based cleaning workflow.
- Generate data quality reports and analytical outputs.

## 📂 Dataset Information

**Dataset:** Online Retail II

**Source:** UCI Machine Learning Repository

**Dataset link:** https://archive.ics.uci.edu/dataset/502/online_retail%2Bii

The dataset contains transaction records from a UK-based online retailer.

It includes two worksheets:

- `Year 2009-2010`
- `Year 2010-2011`

### Dataset Columns

| Column | Description |
|---|---|
| Invoice | Invoice identification number |
| StockCode | Product identification code |
| Description | Product description |
| Quantity | Quantity purchased |
| InvoiceDate | Transaction date and time |
| Price | Unit price |
| Customer ID | Customer identification number |
| Country | Customer's country |

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- OpenPyXL
- Matplotlib

## 📁 Project Structure

```text
Week_2_Data_Collection_Cleaning/
│
├── README.md
│
├── data/
│   ├── raw/
│   │   └── online_retail_II.xlsx
│   │
│   └── processed/
│       └── cleaned_online_retail.csv
│
├── scripts/
│   ├── data_inspection.py
│   ├── data_quality_analysis.py
│   ├── data_cleaning.py
│   └── analytics_summary.py
│
├── outputs/
│   ├── data_quality_report.csv
│   ├── monthly_revenue_summary.csv
│   ├── top_10_products.csv
│   ├── country_revenue_summary.csv
│   ├── revenue_outlier_report.csv
│   ├── monthly_revenue.png
│   └── top_10_products.png
│
└── Week_2_Data_Collection_and_Cleaning_Framework_Report.docx
```

## 🔍 Project Workflow

### 1. Data Inspection

The first Python script loads both Excel worksheets and combines them into a single dataset.

It examines:
- Number of rows and columns.
- Column data types.
- Missing values.
- Duplicate records.
- Dataset memory usage.

### 2. Data Quality Analysis

The second script identifies potential data quality issues, including:

- Missing customer IDs.
- Missing product descriptions.
- Negative quantities.
- Zero and negative prices.
- Cancelled invoice records.

### 3. Data Cleaning

The third script performs the following operations:

- Removes exact duplicate rows.
- Standardises selected text fields.
- Converts dates and numeric columns.
- Handles customer IDs using a nullable integer type.
- Creates flags for unusual and missing values.
- Calculates transaction line totals.
- Exports the cleaned dataset and quality report.

Potentially meaningful records, such as returns and cancellations, are preserved and flagged instead of being automatically deleted.

### 4. Sales Analysis

The final script performs analysis on an eligible positive-value sales subset.

It generates:

- Monthly revenue summary.
- Top 10 products by revenue.
- Country-wise revenue summary.
- Revenue outlier report.
- Monthly revenue chart.
- Top 10 products chart.

The analytical subset excludes cancelled invoices and records with non-positive quantities or prices. These exclusions apply to this particular sales analysis, not to the cleaned master dataset.

## 📊 Data Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 1,067,371 |
| Exact duplicates removed | 34,335 |
| Records after duplicate removal | 1,033,036 |
| Missing descriptions | 4,275 |
| Missing customer IDs | 235,151 |
| Cancelled invoice records | 19,104 |
| Negative quantity records | 22,496 |
| Zero price records | 6,014 |
| Negative price records | 5 |
| Missing invoice dates | 0 |

## 📈 Sales Analysis Results

| Metric | Result |
|---|---:|
| Eligible sales records | 1,007,913 |
| Total revenue | 20,476,260.45 |
| Highest revenue month | November 2011 |
| November 2011 revenue | 1,503,866.78 |
| Highest revenue country | United Kingdom |
| United Kingdom revenue | 17,410,196.12 |

### Top 3 Products by Revenue

| Product | Revenue |
|---|---:|
| Manual | 339,241.29 |
| REGENCY CAKESTAND 3 TIER | 330,590.32 |
| DOTCOM POSTAGE | 309,854.11 |

### Outlier Detection

The Interquartile Range (IQR) method was used to identify potential revenue outliers.

| Measure | Value |
|---|---:|
| Q1 | 4.130 |
| Q3 | 17.700 |
| IQR | 13.570 |
| Upper limit | 38.055 |
| Potential outliers | 84,954 |

Potential outliers are flagged for further investigation and are not automatically removed.

## ▶️ How to Run the Project

### Step 1: Install Python

Install Python 3.9 or later.

### Step 2: Install Required Libraries

Open Command Prompt inside the Week 2 project folder and run:

```bash
py -m pip install pandas numpy openpyxl matplotlib
```

### Step 3: Place the Dataset

Save the original Excel workbook in:

```text
data/raw/online_retail_II.xlsx
```

### Step 4: Run the Python Scripts

Run the scripts in the following order from the Week 2 project folder:

```bash
py scripts/data_inspection.py
```

```bash
py scripts/data_quality_analysis.py
```

```bash
py scripts/data_cleaning.py
```

```bash
py scripts/analytics_summary.py
```

### Step 5: Review the Outputs

After successful execution, check:

- `data/processed/` for the cleaned dataset.
- `outputs/` for quality reports, CSV summaries, and charts.

## 💡 Key Learning Outcomes

Through this project, I gained practical experience in:

- Extracting data from Excel workbooks.
- Combining multiple datasets.
- Identifying and handling missing values.
- Detecting and removing exact duplicates.
- Understanding retail returns and cancelled transactions.
- Applying data quality checks.
- Using the IQR method for outlier detection.
- Performing revenue analysis with Pandas.
- Creating visualisations with Matplotlib.

## 📌 Conclusion

This project demonstrates a practical Python-based data collection and cleaning framework using a real-world retail transaction dataset.

The workflow transforms raw Excel data into a structured, quality-checked dataset while preserving important business information. It also demonstrates how clean data can support meaningful sales analysis and business decision-making.

---

**Project:** Data Analytics Strategist Internship – Week 2  
**Focus:** Data Collection and Cleaning Framework  
**Tools:** Python, Pandas, NumPy, OpenPyXL, Matplotlib
