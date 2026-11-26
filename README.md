# Superstore EDA and Business Insights

An end-to-end Exploratory Data Analysis (EDA) project on the Sample Superstore dataset, focused on understanding retail business performance, identifying sales and profitability trends, and extracting actionable business insights through data analysis and visualization.

## About the Project

Businesses generate large amounts of sales data, but raw data alone does not provide meaningful insights into their performance.

The objective of this project is to analyse the Superstore dataset, understand patterns in sales and profitability, identify relationships between business variables, and present meaningful findings that can support better business decision-making.

This project follows a structured data analysis workflow, covering data understanding, cleaning, feature engineering, statistical analysis, visualization, and business insights.

## Objectives

- Perform end-to-end Exploratory Data Analysis on the Superstore dataset.
- Clean and prepare raw data for analysis.
- Analyse sales, profit, quantity, discounts, and other business metrics.
- Identify patterns and relationships between different variables.
- Examine customer behaviour and purchasing patterns.
- Analyse sales and profit trends over time.
- Calculate and interpret important business KPIs.
- Derive actionable insights from the analysis.

## Technologies Used

- **Python** – Primary programming language.
- **Pandas** – Data manipulation and analysis.
- **NumPy** – Numerical operations.
- **Matplotlib** – Data visualization.
- **Seaborn** – Statistical data visualization.

## Repository Structure

```text
superstore-eda-and-business-insights/
│
├── code/
│   ├── 1-data-understanding.py
│   ├── 2-data-cleaning.py
│   ├── 3-data-engineering.py
│   ├── 4-univariate-analysis.py
│   ├── 5-bivariate-analysis.py
│   ├── 6-multivariate-analysis.py
│   ├── 7-time-analysis.py
│   ├── 8-customer-analysis.py
│   └── 9-kpi-analysis.py
│
├── data/
│   ├── Sample - Superstore.csv
│   └── feature_engineered_superstore.csv
│
├── plots/
│   └── Generated graphs and visualizations
│
├── report/
│   └── Superstore_EDA_Report.pdf
│
├── README.md
└── .gitignore
```

## Project Workflow

The project is divided into nine stages:

### 1. Data Understanding
Examining the dataset's structure, dimensions, columns, data types, and general characteristics to understand the available information.

### 2. Data Cleaning
Identifying and handling data quality issues, preparing the dataset for further analysis.

### 3. Data Engineering
Performing feature engineering and creating additional variables to support deeper analysis.

### 4. Univariate Analysis
Studying individual variables to understand their distributions, frequencies, and patterns.

### 5. Bivariate Analysis
Exploring relationships between two variables to identify meaningful patterns and trends.

### 6. Multivariate Analysis
Examining relationships involving multiple variables to gain a broader understanding of business performance.

### 7. Time Analysis
Analysing sales and profit trends across different time periods to identify temporal patterns and business trends.

### 8. Customer Analysis
Examining customer-related patterns and purchasing behaviour to understand customer activity and contribution to business performance.

### 9. KPI Analysis
Calculating and interpreting key performance indicators to evaluate the overall performance of the business.

## Key Performance Indicators (KPIs)

The following KPIs were calculated during the analysis:

| KPI | Value |
|---|---:|
| Total Sales | 2,297,200.86 |
| Total Profit | 286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Average Order Value | 458.61 |
| Overall Profit Margin | 12.47% |
| Total Quantity Sold | 37,873 |
| Average Discount | 15.62% |
| Average Shipping Duration | 3.96 days |

### Additional Observation

The analysis identified **1,871 transactions with negative profit**, highlighting the importance of examining loss-making transactions and understanding the relationship between discounts, sales, and profitability.

## Dataset

The project uses the **Sample Superstore** dataset.

The `data/` directory contains two dataset versions:

- `Sample - Superstore.csv` – The original dataset used as the starting point for the analysis.
- `feature_engineered_superstore.csv` – The dataset containing additional features created during the analysis.

## Visualizations

The `plots/` directory contains the graphs and visualizations generated throughout the analysis, covering different aspects of sales, profitability, customer behaviour, and business performance.

## Project Report

A detailed project report documenting the methodology, analysis, visualizations, findings, and conclusions is available in the `report/` directory.

## Conclusion

This project demonstrates how exploratory data analysis can transform raw retail data into meaningful business insights.

By examining sales performance, profitability, customer activity, discounts, and time-based trends, the analysis provides a better understanding of the factors influencing business performance.

It also demonstrates the practical application of Python and its data analysis libraries in solving real-world analytical problems.

---

**Project Category:** Data Analysis | Exploratory Data Analysis  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn
