# 📊 Retail Sales Analytics

![Python](https://img.shields.io/badge/Python-3.x-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![SQL](https://img.shields.io/badge/SQL-Analysis-orange)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)

## 📌 Project Overview

Retail Sales Analytics is an end-to-end Data Analytics project that demonstrates the complete analytics workflow—from raw CSV data to interactive business dashboards.

The project uses:
- Python for data cleaning and preprocessing
- PostgreSQL for database storage
- SQL for business analysis
- Power BI for dashboard visualization

# ❓ Why This Project?

Retail businesses generate thousands of sales transactions every day. Raw sales data alone does not provide meaningful insights for decision-making. Businesses need a structured analytics process to clean, organize, analyze, and visualize their data.

This project demonstrates a complete Data Analytics workflow by transforming raw retail sales data into actionable business insights. It showcases how different tools work together to solve real-world business problems.

The project simulates the workflow followed by Data Analysts in organizations, starting from raw data collection and ending with an interactive dashboard that supports business decisions.

# 🎯 Problem Statement

Retail companies often face challenges such as:

- Inconsistent and unclean data
- Difficulty identifying sales trends
- Lack of customer purchasing insights
- Manual reporting that consumes time
- Limited visibility into business performance

Without proper data analysis, organizations cannot make informed decisions regarding sales, inventory, marketing strategies, or customer behavior.

# 💡 Solution

This project provides an end-to-end data analytics solution by:

- Cleaning and preprocessing raw sales data using Python.
- Storing structured data in PostgreSQL.
- Performing business analysis using SQL.
- Creating interactive dashboards using Power BI.
- Generating insights that help businesses make data-driven decisions.

The entire workflow represents a real-world analytics pipeline commonly used in industry.

# 🌍 Real-World Applications

This project can be applied in various industries, including:

- Retail Stores
- E-commerce Platforms
- Supermarkets
- Shopping Malls
- Fashion Brands
- Electronics Stores
- Grocery Chains

Businesses can use similar analytics to:

- Monitor sales performance
- Identify top-selling product categories
- Understand customer purchasing behavior
- Analyze monthly sales trends
- Improve inventory planning
- Support strategic business decisions

# 🔄 Why an End-to-End Project?

Instead of using only one tool, this project demonstrates the complete analytics lifecycle.

```
Raw Dataset
      │
      ▼
Python
(Data Cleaning & Feature Engineering)
      │
      ▼
PostgreSQL
(Data Storage)
      │
      ▼
SQL
(Business Analysis)
      │
      ▼
Power BI
(Data Visualization)
      │
      ▼
Business Insights
```

This workflow reflects the responsibilities of a Data Analyst in a real organization. It shows the ability to work with multiple technologies rather than relying on a single tool.

---

# 🎯 Objectives

- Clean and preprocess retail sales data
- Store cleaned data in PostgreSQL
- Perform SQL-based business analysis
- Build an interactive Power BI dashboard
- Generate business insights for decision making

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Data Cleaning & EDA |
| Pandas | Data Manipulation |
| PostgreSQL | Database |
| SQLAlchemy | Python-PostgreSQL Connection |
| SQL | Data Analysis |
| Power BI | Dashboard |
| VS Code | Development |

---

# 📂 Project Structure

```text
RETAIL-SALES-ANALYTICS/
│
├── data/
│   ├── retail_sales_dataset.csv
│   └── retail_sales_cleaned.csv
│
├── powerbi/
│   └── retail_sales_dashboard.pbix
│
├── python/
│   ├── cleaning.py
│   └── connect_postgresql.py
│
├── screenshots/
│   ├── dashboard.png
│   └── postgresql.png
│
├── sql/
│   └── analysis_queries.sql
│
└── README.md
```

---

# 🔄 Project Workflow

Raw CSV Dataset

⬇

Python Data Cleaning

⬇

Clean Dataset

⬇

PostgreSQL Database

⬇

SQL Analysis

⬇

Power BI Dashboard

⬇

Business Insights

---

# 🐍 Python Implementation

## cleaning.py

- Load CSV
- Explore dataset
- Check missing values
- Remove duplicates
- Validate Total Amount
- Convert Date datatype
- Create Year, Month, Month Name, Day
- Create Age Groups
- Perform Exploratory Data Analysis
- Save cleaned dataset

## connect_postgresql.py

- Connect Python with PostgreSQL
- Create SQLAlchemy engine
- Upload cleaned dataset
- Create sales table

---

# 🗄️ PostgreSQL

The cleaned dataset is imported into PostgreSQL using SQLAlchemy.

Database Name

```
retail_sales
```

Table Name

```
sales
```

---

# 📝 SQL Analysis

The project includes SQL queries for:

- SELECT
- WHERE
- DISTINCT
- GROUP BY
- HAVING
- ORDER BY
- LIMIT
- Aggregate Functions
- Window Functions
- Ranking
- Running Total
- Business Analysis

---

# 📊 Power BI Dashboard

Dashboard includes:

- KPI Cards
- Total Revenue
- Average Sales
- Maximum Sales
- Revenue by Category
- Revenue by Gender
- Revenue by Age Group
- Monthly Sales Trend
- Interactive Slicers

---

# 💡 Business Insights

- Highest revenue generating product category
- Monthly sales trends
- Customer purchasing behavior
- Gender-wise sales comparison
- Age group analysis

---

# 🚀 Skills Demonstrated

- Data Cleaning
- Feature Engineering
- Exploratory Data Analysis
- SQL Query Writing
- PostgreSQL
- Data Visualization
- Dashboard Design
- Business Intelligence

---

# ▶️ Installation

```bash
git clone https://github.com/Kruthinayak-github/Retail-Sales-Analytics.git
```

Install dependencies

```bash
pip install pandas sqlalchemy psycopg2
```

Run

```bash
python cleaning.py
python connect_postgresql.py
```

Open:

- PostgreSQL
- Power BI Dashboard (.pbix)

---


# 📷 Project Screenshots

## 📊 Power BI Dashboard

![Power BI Dashboard](screenshots/dashboard.png)

---

## 🗄️ PostgreSQL Database

![PostgreSQL](screenshots/postgresql.png)
---

# 🎓 What I Learned

During this project, I gained practical experience in:

- Data Cleaning using Python and Pandas
- Handling missing and duplicate data
- Feature Engineering
- Exploratory Data Analysis (EDA)
- Connecting Python with PostgreSQL
- Writing SQL queries for business analysis
- Building interactive Power BI dashboards
- Data storytelling through visualization
- End-to-end analytics workflow
- GitHub project documentation

  ## Business Questions Answered

- Which product category generated the highest revenue?
- Which month had the highest sales?
- Which customer age group spent the most?
- Which gender contributed more revenue?

# 📈 Future Improvements

- Add predictive analytics
- Build interactive web dashboard
- Automate ETL pipeline
- Deploy using Streamlit

---

# 👩‍💻 Author

**Kruthi**

GitHub:
https://github.com/Kruthinayak-github

LinkedIn:
https://linkedin.com/in/kruthi-33b000301

---

