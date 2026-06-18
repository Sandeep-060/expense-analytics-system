import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

import matplotlib.pyplot as plt

from database.expense_db import (
    get_category_wise_spending,
    get_monthly_spending,
    get_yearly_spending,
    get_top_expenses,
    get_category_frequency
)

# Output Folder
CHART_FOLDER = (project_root /"charts")
CHART_FOLDER.mkdir(parents=True,exist_ok=True)

# 1 Category Wise Spending
def generate_category_spending_chart():

    data = get_category_wise_spending()

    categories = [row[0] for row in data]
    totals = [float(row[1]) for row in data]
    plt.figure(figsize=(8, 5))
    plt.bar(categories,totals)
    plt.title("Category Wise Spending")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig(CHART_FOLDER /"category_spending.png")
    plt.close()
    print("Category Spending Chart Saved")

# 2 Monthly Spending Trend
def generate_monthly_spending_chart():

    data = get_monthly_spending()
    months = [row[0] for row in data]
    totals = [float(row[1]) for row in data ]
    plt.figure(figsize=(12,5))
    plt.plot(months,totals,marker="o")
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.xticks(months[::3],rotation=45)
    plt.tight_layout()
    plt.savefig(CHART_FOLDER /"monthly_spending.png")
    plt.close()
    print("Monthly Spending Chart Saved")

# 3 yearly Spending Trend
def generate_yearly_spending_chart():

    data = get_yearly_spending()
    years = [str(int(row[0])) for row in data]
    totals = [float(row[1]) for row in data]
    plt.figure(figsize=(8,5))
    plt.bar(years,totals)
    plt.title("Yearly Spending Trend")
    plt.xlabel("Year")
    plt.ylabel("Total Spending")
    plt.tight_layout()
    plt.savefig(CHART_FOLDER /"yearly_spending.png")
    plt.close()
    print("Yearly Spending Chart Saved")

# 4 Category Distribution Pie
def generate_category_distribution_chart():

    data = get_category_wise_spending()
    categories = [row[0] for row in data ]
    totals = [float(row[1]) for row in data]
    plt.figure(figsize=(8, 8))
    plt.pie(totals,labels=categories,autopct="%1.1f%%")
    plt.title("Category Distribution")
    plt.savefig(CHART_FOLDER /"category_distribution.png")
    plt.close()
    print("Category Distribution Chart Saved")

# 5 Top 10 Expenses
def generate_top_expenses_chart():

    data = get_top_expenses()
    descriptions = [row[3][:25] for row in data]
    amounts = [float(row[1]) for row in data]
    plt.figure(figsize=(10, 6))
    plt.barh(descriptions,amounts)
    plt.title("Top 10 Highest Expenses")
    plt.xlabel("Amount")
    plt.tight_layout()
    plt.savefig(CHART_FOLDER /"top_expenses.png")
    plt.close()
    print("Top Expenses Chart Saved")

# 6 Category Frequency
def generate_category_frequency_chart():

    data = get_category_frequency()
    categories = [row[0] for row in data]
    counts = [row[1] for row in data]
    plt.figure(figsize=(8, 5))
    plt.bar(categories,counts)
    plt.title("Expense Frequency By Category")
    plt.xlabel("Category")
    plt.ylabel("Number Of Expenses")
    plt.tight_layout()
    plt.savefig(CHART_FOLDER /"category_frequency.png")
    plt.close()
    print("Category Frequency Chart Saved")


if __name__ == "__main__":
    generate_category_spending_chart()
    generate_monthly_spending_chart()
    generate_yearly_spending_chart()
    generate_category_distribution_chart()
    generate_top_expenses_chart()
    generate_category_frequency_chart()
    print("\nAll Charts Generated Successfully")