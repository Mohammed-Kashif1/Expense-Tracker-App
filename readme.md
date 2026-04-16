# 📊 Expense Tracker App using Data Science

## Overview
This is a Data Science portfolio project that simulates financial data, processes it using Pandas, and visualizes spending trends through an interactive Streamlit web dashboard.

It serves as a demonstration of the **Full Data Lifecycle**: 
`Data Generation ➡️ Data Cleaning ➡️ Exploratory Data Analysis (EDA) ➡️ Visualization ➡️ Actionable Insights`

## 📸 Interactive Dashboard Previews
> **Note:** The app features a multi-tab interface for clear financial segmentation.

### 1. Overall Financial Health (Cashflow)
*(Provides top-level KPIs and a side-by-side comparison of Monthly Income vs. Expenses)*
<br>
![Financial Overview Dashboard](images/dashboard.png)
![Financial Overview Dashboard](images/income vs expenses.png)

### 2. Expense Analysis
*(Breaks down where money is going with interactive category filters)*
<br>
![Expense Analysis Tab](images/expenses1.png)
![Expense Analysis Tab](images/expenses2.png)


### 3. Income Analysis
*(Visualizes revenue streams and monthly earning trends)*
<br>
![Income Analysis Tab](images/income1.png)
![Income Analysis Tab](images/income2.png)
![Income Analysis Tab](images/income3.png)

## Problem Statement
Individuals and businesses often struggle to identify where their money is going, leading to poor financial planning. 

## Solution
This app ingests transactional data, categorizes expenses, and provides actionable insights (KPIs, trends, and category-wise breakdowns) to help users make informed financial decisions.

## Tech Stack
* **Language:** Python
* **Data Processing:** Pandas, NumPy
* **Data Visualization:** Matplotlib, Seaborn
* **UI/Dashboard:** Streamlit

## How to Run
1. Clone the repository: `git clone https://github.com/yourusername/Expense-Tracker-Data-Science.git`
2. Install requirements: `pip install -r requirements.txt`
3. Generate synthetic data: `python src/generate_data.py`
4. Run the app: `streamlit run src/app.py`

## Features
* **Dynamic Filtering:** Filter expenses by category.
* **KPIs:** Instant calculation of Total Spent, Average Transaction, and Top Spending Category.
* **Trend Analysis:** Line charts showing month-over-month spending.
##

Developed with ❤️ by MOHAMMED KASHIF HUSSAIN | Designed for Data Science & Analyst Portfolios.