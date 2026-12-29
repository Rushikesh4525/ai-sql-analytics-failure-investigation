# AI-Powered SQL Analytics & Failure Investigation System

An end-to-end analytics project that combines MySQL, Python, Pandas, Streamlit and Gemini AI to generate business reports, monitor data quality and investigate data failures.

## Project Overview

This project automates business reporting and data quality monitoring. It uses SQL queries to generate business insights, Python to validate data quality, and Gemini AI to explain detected failures and recommend corrective actions.

## Key Features

- **30 SQL Business Reports:** Revenue analysis, customer spending, product performance, payment analysis, rankings and more.
- **Data Quality Monitoring:** Automated checks for missing customer information, missing order items, missing payments and order total mismatches.
- **AI-Powered Investigation:** Gemini AI analyzes data quality failures, explains root causes and suggests corrective actions.
- **Interactive Dashboard:** Streamlit dashboard with KPI cards, charts, business reports, data quality results and AI investigations.
- **Automated Pipeline:** Python pipeline orchestrated through Windows Task Scheduler.
- **Report Export:** Business reports generated as CSV files.

## Technology Stack

- MySQL
- Python
- SQL
- Pandas
- Streamlit
- Plotly
- Google Gemini API
- Git and GitHub
- Windows Task Scheduler

## Project Structure

```text
AI_SQL_Analytics.py/
+-- logs/
+-- python/
¦   +-- __init__.py
¦   +-- db_connection.py
¦   +-- report_generator.py
¦   +-- data_quality.py
¦   +-- ai_investigator.py
+-- reports/
+-- sql/
¦   +-- business_reports.sql
+-- app.py
+-- main.py
+-- run_pipeline.py
+-- run_ai_bat.bat
+-- requirements.txt
+-- .gitignore
+-- README.md
```

## Pipeline Workflow

1. Connect to the MySQL database.
2. Execute SQL business reports.
3. Export report results to CSV files.
4. Run automated data quality checks.
5. Store data quality results in MySQL.
6. Send new failures for Gemini AI investigation.
7. Store AI explanations and suggested actions.
8. Display analytics and investigation results in the Streamlit dashboard.

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_SQL_Analytics.py
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure MySQL

Create a MySQL database named:

```sql
CREATE DATABASE ai_sql_analytics;
```

Configure these environment variables on your machine:

- MYSQL_HOST
- MYSQL_USER
- MYSQL_PASSWORD
- MYSQL_DATABASE
- MYSQL_PORT

Configure the Google Gemini API key using:

- GOOGLE_API_KEY

Never commit passwords or API keys to GitHub.

### 4. Prepare the database

Execute the project's database schema and sample data SQL scripts if provided.

### 5. Run the pipeline

```bash
python -m run_pipeline
```

### 6. Launch the dashboard

```bash
python -m streamlit run app.py
```

## Learning Outcomes

- Writing advanced SQL queries for business analysis.
- Performing data quality validation using Python and SQL.
- Automating analytical reporting workflows.
- Integrating Gemini AI for failure investigation.
- Building interactive dashboards using Streamlit and Plotly.
- Managing project versions using Git and GitHub.

## Author

**Rushikesh Panmand**

GitHub: [@Rushikesh4525](https://github.com/Rushikesh4525)
