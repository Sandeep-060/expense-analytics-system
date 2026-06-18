# Expense Analytics System

A Python-based Expense Analytics System that helps users manage expenses, analyze spending patterns, generate visual reports, export data, and create professional PDF reports.

---

## Project Overview

Expense Analytics System is a command-line application built using Python, PostgreSQL (Supabase), Pandas, Matplotlib, and ReportLab.

The application allows users to:

* Add expenses
* View expenses
* Update expenses
* Delete expenses
* Analyze spending patterns
* Generate charts
* Export expense data to CSV
* Generate PDF reports

---

## Features

### Expense Management

* Add new expenses
* View all expenses
* Update existing expenses
* Delete expenses

### Analytics

* Total Spending
* Category Wise Spending
* Monthly Spending Analysis
* Yearly Spending Analysis
* Highest Expense
* Lowest Expense

### Data Visualization

The system automatically generates:

* Category Spending Chart
* Category Distribution Pie Chart
* Category Frequency Chart
* Monthly Spending Trend Chart
* Yearly Spending Trend Chart
* Top Expenses Chart

### Export Functionality

#### CSV Export

Exports all expense records into:

exports/expenses.csv

#### PDF Report Generation

Generates a professional report containing:

* Executive Summary
* Category Analysis
* Spending Statistics
* Visual Charts

Output:

reports/Expense_Report.pdf

---

## Tech Stack

### Backend

* Python

### Database

* PostgreSQL (Supabase)

### Data Analysis

* Pandas

### Visualization

* Matplotlib

### PDF Generation

* ReportLab

### Environment Management

* Python Dotenv

---

## Project Structure
``` bash
expense_analytics_system/

├── database/
│   ├── connection.py
│   ├── expense_db.py
│   └── schema.py
│
├── services/
│   ├── data_loader.py
│   ├── export_service.py
│   └── pdf_report_service.py
│
├── visualization/
│   └── expense_charts.py
│
├── scripts/
│   └── seed_data.py
│
├── charts/
│
├── exports/
│
├── reports/
│
├── .env
├── main.py
└── requirements.txt
```
---

## Database Schema

Table: expenses

| Column       | Type               |
| ------------ | ------------------ |
| expense_id   | SERIAL PRIMARY KEY |
| amount       | NUMERIC            |
| category     | VARCHAR            |
| description  | TEXT               |
| expense_date | DATE               |
| created_at   | TIMESTAMP          |

---


## Installation

Clone the repository:
``` bash
git clone https://github.com/sandeep-1706/expense-analytics-system.git
```

Move into project directory:
```bash
cd expense-analytics-system
```
Create virtual environment:
```bash
python -m venv eas_env
```
Activate virtual environment:

Windows:
```bash
eas_env\Scripts\activate
```
Install dependencies:
```bash
pip install -r requirements.txt
```
---
## Supabase Setup

Create a Supabase project.

Obtain:

Database Name,
Host,
Port,
User,
Password

## Environment Variables

Create a .env file and add:

user=YOUR_DB_USER

password=YOUR_DB_PASSWORD

host=YOUR_DB_HOST

port=YOUR_DB_PORT

dbname=YOUR_DB_NAME

---

## Create Database Table

Run:
```bash
python database/schema.py
```
This creates:

expenses

table.

## Generate Sample Data (Optional)

Run:
```bash
python scripts/seed_data.py
```
This generates sample expense records.

Useful for generating sample expenses quickly for testing analytics, visualizations, CSV export, and PDF reports.

## Run Application
```bash
python main.py
```
---

## Screenshots

### Supabase Database

![Database](screenshots/database.png)

### Expense Analytics Charts

![Charts](screenshots/charts.png)

### Generated PDF Report

![PDF](screenshots/pdf_report.png)

## Sample Workflow

1. Add Expense
2. View Expenses
3. Update Expense
4. Delete Expense
5. Analytics
6. Export CSV
7. Generate PDF Report

---

## Output Examples

### Database Storage

Expenses are stored in PostgreSQL (Supabase).

### Generated Charts

* Category Distribution
* Category Frequency
* Monthly Spending Trend
* Yearly Spending Trend
* Top Expenses

### CSV Export

exports/expenses.csv

### PDF Report

reports/Expense_Report.pdf

---

## Learning Outcomes

This project helped in understanding:

* Python Project Structure
* PostgreSQL Database Integration
* SQL Query Design
* CRUD Operations
* Data Analysis using Pandas
* Data Visualization using Matplotlib
* PDF Report Generation using ReportLab
* Environment Variable Management
* Modular Application Design

---

## Future Improvements

* Flask Web Interface
* User Authentication
* Dashboard with Interactive Charts
* Expense Filtering
* Budget Tracking
* AI-Based Spending Insights

---

## Author

Sandeep T

B.Tech AIML Student

Python | Data Analytics | Machine Learning
