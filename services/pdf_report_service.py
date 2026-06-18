from datetime import datetime
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    Table,
    TableStyle,
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from database.expense_db import (
    get_total_spending,
    get_highest_expense,
    get_lowest_expense,
    get_category_wise_spending,
    get_all_expenses,
)
import os
from visualization.expense_charts import (
    generate_category_spending_chart,
    generate_monthly_spending_chart,
    generate_yearly_spending_chart,
    generate_category_distribution_chart,
    generate_top_expenses_chart,
    generate_category_frequency_chart
)

os.makedirs("reports",exist_ok=True)

def generate_all_charts():
    generate_category_spending_chart()
    generate_monthly_spending_chart()
    generate_yearly_spending_chart()
    generate_category_distribution_chart()
    generate_top_expenses_chart()
    generate_category_frequency_chart()

def generate_pdf_report():
    generate_all_charts()
    pdf_path = "reports/Expense_Report.pdf"
    doc = SimpleDocTemplate(pdf_path)
    styles = getSampleStyleSheet()
    content = []

    # TITLE PAGE
    content.append(
        Paragraph(
            "Expense Analytics Report",
            styles["Title"]
        )
    )
    content.append(
        Paragraph(
            f"Generated On: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 30))

    total_spending = get_total_spending()
    highest = get_highest_expense()
    lowest = get_lowest_expense()
    total_expenses = len(get_all_expenses())
    categories = get_category_wise_spending()

    summary_data = [
        ["Metric", "Value"],
        ["Total Spending", f"{total_spending}/-"],
        ["Total Transactions", total_expenses],
        ["Highest Expense", f"{highest[1]}/-"],
        ["Lowest Expense", f"{lowest[1]}/-"],
        ["Categories Used", len(categories)]
    ]

    table = Table(
        summary_data,
        colWidths=[220, 220]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
            ("GRID", (0,0), (-1,-1), 1, colors.black),
            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
            ("BOTTOMPADDING", (0,0), (-1,0), 10),
        ])
    )

    content.append(
        Paragraph(
            "Executive Summary",
            styles["Heading1"]
        )
    )

    content.append(table)

    content.append(Spacer(1, 25))

    content.append(
        Paragraph(
            f"Highest Expense Category : {highest[2]}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Lowest Expense Category : {lowest[2]}",
            styles["Normal"]
        )
    )

    # content.append(PageBreak())

    # CATEGORY ANALYSIS PAGE
    content.append(Spacer(1, 30))

    content.append(
        Paragraph(
            "Category Wise Spending",
            styles["Heading1"]
        )
    )

    content.append(Spacer(1, 10))

    category_table_data = [
        ["Category", "Total Spending"]
    ]

    for category, amount in categories:
        category_table_data.append(
            [category, f"{amount}/-"]
        )

    category_table = Table(
        category_table_data,
        colWidths=[220, 220]
    )

    category_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
            ("GRID", (0,0), (-1,-1), 1, colors.black),
            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ])
    )

    content.append(category_table)

    content.append(PageBreak())

    # CHARTS

    charts = [
        (
            "Category Spending Distribution",
            "charts/category_distribution.png"
        ),
        (
            "Category Frequency",
            "charts/category_frequency.png"
        ),
        (
            "Category Wise Spending",
            "charts/category_spending.png"
        ),
        (
            "Monthly Spending Trend",
            "charts/monthly_spending.png"
        ),
        (
            "Yearly Spending Trend",
            "charts/yearly_spending.png"
        ),
        (
            "Top Expenses",
            "charts/top_expenses.png"
        ),
    ]

    for title, path in charts:

        content.append(
            Paragraph(
                title,
                styles["Heading1"]
            )
        )

        content.append(
            Spacer(1, 10)
        )

        img = Image(path)

        img.drawWidth = 450
        img.drawHeight = 400

        content.append(img)

        content.append(
            PageBreak()
        )

    doc.build(content)

    return pdf_path