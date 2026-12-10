# 📊 Week 3 – Exploratory Data Analysis and Visualization Strategy

## 🚀 Project Overview
This project focuses on conducting **Exploratory Data Analysis (EDA)** on the Online Retail II dataset to discover sales patterns, customer behaviour, product performance, revenue trends, and potential anomalies.

The analysis uses Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn to perform statistical analysis and create meaningful visualizations.

## 📁 Dataset Information
- **Dataset:** Online Retail II
- **Source:** UCI Machine Learning Repository
- **DOI:** https://doi.org/10.24432/C5CG69
- **Original records:** 1,067,371
- **Records after duplicate removal:** 1,033,036
- **Eligible sales records:** 1,007,913

⚠️ **Note:** The cleaned dataset is not included in this GitHub repository because the CSV file exceeds GitHub's browser upload size limit. Obtain the original dataset from the UCI source and prepare the cleaned dataset using the Week 2 workflow. Place the resulting file at `data/processed/cleaned_online_retail.csv`.

## 🗂️ Project Structure

```text
Week_3_EDA_Visualization/
│
├── 📂 data/
│   └── 📂 processed/
│       └── README.md
│
├── 📂 scripts/
│   ├── eda_data_summary.py
│   ├── eda_key_variables.py
│   ├── eda_univariate_analysis.py
│   ├── eda_bivariate_analysis.py
│   ├── eda_outlier_analysis.py
│   ├── eda_time_series_analysis.py
│   ├── eda_customer_country_analysis.py
│   └── eda_final_insights.py
│
├── 📂 outputs/
│   ├── 📈 Descriptive statistics and data-quality summaries
│   ├── 📊 Univariate and bivariate analysis charts
│   ├── 🔥 Correlation heatmap and matrix
│   ├── 📉 Outlier analysis summaries
│   ├── 📅 Monthly and yearly revenue charts
│   ├── 🌍 Customer and country analysis charts
│   └── 📋 Final EDA insights report
│
└── 📂 reports/
    └── 📄 Week_3_EDA_Visualization_Strategy_Report.docx
```

## 🔍 Analysis Performed

### 1. 🧹 Data Summary and Quality Assessment
- Examined dataset dimensions, column names, data types, missing values, and duplicate records.
- Generated descriptive statistics for numerical variables.
- Identified unique customers, products, invoices, and countries.

### 2. 🛍️ Key Variable Analysis
- Examined important categorical variables such as Country, Description, and StockCode.
- Identified frequently occurring products and countries.

### 3. 📊 Univariate Analysis
- Studied Quantity, Price, and Line_Total distributions.
- Created histograms and boxplots.
- Examined skewness and spread in the sales variables.

### 4. 🔗 Bivariate Analysis
- Examined relationships between Quantity, Price, and Line_Total.
- Created scatter plots and a correlation heatmap.
- Compared revenue across countries and products.

### 5. 🚨 Outlier and Anomaly Analysis
- Applied the Interquartile Range (IQR) method and Z-score method.
- Identified unusually high quantities, prices, and transaction values.
- Retained potential outliers for investigation rather than automatically deleting them.

### 6. 📅 Time-Series Analysis
- Analyzed monthly and yearly revenue trends.
- Identified periods of higher and lower sales.
- Created monthly revenue, yearly revenue, and monthly transaction visualizations.

### 7. 🌍 Customer and Country Analysis
- Identified the highest-revenue countries and customers.
- Compared geographic sales contributions.
- Generated customer and country revenue summaries.

## 💡 Key Findings

| 📌 Metric | 📊 Result |
|---|---:|
| Total dataset records | 1,033,036 |
| Eligible sales records | 1,007,913 |
| Total revenue | £20,476,260.45 |
| Unique customers in eligible sales | 5,878 |
| Unique countries | 43 |
| Unique products in eligible sales | 4,916 |
| Average revenue per invoice | £510.92 |
| 🏆 Highest-revenue country | United Kingdom |
| United Kingdom revenue | £17,410,196.12 |
| 🥇 Highest-revenue customer | 18102 |
| 📅 Peak revenue month | November 2011 |
| 💰 Peak monthly revenue | £1,503,866.78 |

### 🔗 Correlation Findings
- Quantity and Line_Total correlation: **0.8069**
- Price and Line_Total correlation: **0.2470**
- Quantity and Price correlation: **-0.0039**

The relationship between quantity and revenue is strong and positive. These correlations should be interpreted carefully because Line_Total is calculated using Quantity multiplied by Price.

## 🛠️ Tools and Technologies
- 🐍 Python 3
- 🐼 Pandas
- 🔢 NumPy
- 📈 Matplotlib
- 🎨 Seaborn
- 💻 Visual Studio Code / Python environment
- 🐙 GitHub

## ▶️ How to Run the Project

**Step 1:** Install the required Python libraries:

```bash
py -m pip install pandas numpy matplotlib seaborn openpyxl
```

**Step 2:** Ensure the cleaned dataset is available at:

```text
data/processed/cleaned_online_retail.csv
```

**Step 3:** Open Command Prompt in the `Week_3_EDA_Visualization` project folder.

**Step 4:** Run the analysis scripts in the following order:

```bash
py scripts/eda_data_summary.py
py scripts/eda_key_variables.py
py scripts/eda_univariate_analysis.py
py scripts/eda_bivariate_analysis.py
py scripts/eda_outlier_analysis.py
py scripts/eda_time_series_analysis.py
py scripts/eda_customer_country_analysis.py
py scripts/eda_final_insights.py
```

**Step 5:** View the generated CSV summaries and PNG visualizations in the `outputs` folder.

## 📦 Project Deliverables
- 📄 Week 3 Exploratory Data Analysis and Visualization Strategy report (DOCX).
- 🐍 Python scripts for EDA and statistical analysis.
- 🧹 Data-quality and descriptive-statistics summaries.
- 📊 Visualization charts and correlation analysis.
- 🚨 Outlier and time-series analysis.
- 📋 Final EDA insights report.

## 🎯 Conclusion
This project demonstrates a structured EDA workflow for transforming a large retail dataset into meaningful business insights. The analysis highlights revenue trends, customer contributions, product performance, geographic sales patterns, and potential anomalies.

The findings provide a foundation for data-driven business decisions and further analytical work.

---

### 🏢 Internship Information
**Internship Task:** Week 3 – Conduct Exploratory Data Analysis and Visualization Strategy.

**Status:** ✅ Completed
