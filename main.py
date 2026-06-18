from datetime import datetime
from database.connection import get_connection
from database.expense_db import (
    insert_expense,
    get_all_expenses,
    get_expense_by_id,
    update_amount,
    update_category,
    update_description,
    update_date,
    update_full_expense,
    delete_expense_by_id,
    get_total_spending,
    get_category_wise_spending,
    get_monthly_spending,
    get_yearly_spending,
    get_highest_expense,
    get_lowest_expense,
)
from services.export_service import export_csv
from services.pdf_report_service import generate_pdf_report

class EAS:

    def __init__(self):
        conn = get_connection()
        if conn:
            print("Database Connected Successfully")
            conn.close()
        else:
            print("Database Connection Failed")
            return 
        self.menu()

    def menu(self):

        while True:
            print("\n" + "=" * 50)
            print("Welcome to Expense Analytics System")
            print("1. Add Expense")
            print("2. view Expense")
            print("3. update Expense")
            print("4. delete Expense")
            print("5. Analytics")
            print("6. Export CSV")
            print("7. Generate PDF Report")
            print("0. Exit")
            choice = input("Enter your choice: ").strip()
            if choice == "1":
                self.add_item()
            elif choice == "2":
                self.get_item()
            elif choice == "3":
                self.update_expense()
            elif choice == "4":
                self.delete_expense()
            elif choice == "5":
                self.analytics_menu()
            elif choice == "6":
                self.export_csv_file()
            elif choice == "7":
                path = generate_pdf_report()
                print(f"\nPDF Report Generated Successfully")
                print(f"Location: {path}")
            elif choice == "0":
                self.exit()
                break
            else:
                print("Invalid Choice! Try Again.")

    def exit(self):
        print("Exiting Application...")

    def get_amount(self):

        while True:
            amount = input("Enter Amount: ").strip()
            try:
                amount = float(amount)
                if amount <= 0:
                    print("Amount must be greater than 0")
                    continue
                return amount
            except ValueError:
                print("Please enter a valid number")

    def get_category(self):

        categories = {
            "1": "Food",
            "2": "Travel",
            "3": "Shopping",
            "4": "Entertainment",
            "5": "Healthcare",
            "6": "Bills",
            "7": "Other"
        }

        while True:
            print("\nSelect Category")
            print("1. Food")
            print("2. Travel")
            print("3. Shopping")
            print("4. Entertainment")
            print("5. Healthcare")
            print("6. Bills")
            print("7. Other")
            choice = input("Enter Category Choice: ").strip()
            if choice in categories:
                return categories[choice]
            print("Invalid Category Choice")

    def get_description(self):

        description = input("Enter Description: ").strip()
        return description

    def get_expense_date(self):

        while True:
            date_input = input("Enter Expense Date (YYYY-MM-DD): ").strip()
            try:
                expense_date = datetime.strptime(date_input,"%Y-%m-%d").date()
                return expense_date
            except ValueError:
                print("Invalid Date Format. Use YYYY-MM-DD")

    def add_item(self):

        print("\nAdd Expense")
        amount = self.get_amount()
        category = self.get_category()
        description = self.get_description()
        expense_date = self.get_expense_date()
        print("\nExpense Summary")
        print("-" * 30)
        print(f"Amount      : {amount}")
        print(f"Category    : {category}")
        print(f"Description : {description}")
        print(f"Date        : {expense_date}")
        result = insert_expense(amount,category,description,expense_date)
        if result:
            print("Expense Added Successfully")
        else:
            print("Failed To Add Expense")

    def get_item(self):
        result=get_all_expenses()
        if not result:
            print("No Expenses Found")
            return 
        print("\nExpenses")
        print("=" * 90)
        print(
            f"{'ID':<5}"
            f"{'Amount':<12}"
            f"{'Category':<15}"
            f"{'Description':<25}"
            f"{'Date':<15}"
        )
        print("-" * 90)
        for expense in result:
            print(
                f"{expense[0]:<5}"
                f"{str(expense[1]):<12}"
                f"{expense[2]:<15}"
                f"{expense[3][:20]:<25}"
                f"{str(expense[4]):<15}"
            )

    def get_expense_id(self):

        while True:
            expense_id = input("Enter Expense ID: ").strip()
            try:
                expense_id = int(expense_id)
                if expense_id <= 0:
                    print("Expense ID must be positive")
                    continue
                return expense_id
            except ValueError:
                print("Enter a valid Expense ID")

    def update_expense(self):

        self.get_item()
        expense_id = self.get_expense_id()
        expense = get_expense_by_id(expense_id)
        if not expense:
            print("Expense Not Found")
            return
        print("\nUpdate Options")
        print("1. Amount")
        print("2. Category")
        print("3. Description")
        print("4. Date")
        print("5. Entire Expense")
        print("0. Cancel")

        choice = input("Enter Choice: ").strip()

        if choice == "1":
            amount = self.get_amount()
            result = update_amount(expense_id,amount)
        elif choice == "2":
            category = self.get_category()
            result = update_category(expense_id,category)
        elif choice == "3":
            description = self.get_description()
            result = update_description(expense_id,description)
        elif choice == "4":
            expense_date = (self.get_expense_date())
            result = update_date(expense_id,expense_date)
        elif choice == "5":
            amount = self.get_amount()
            category = self.get_category()
            description = self.get_description()
            expense_date = self.get_expense_date()
            result = update_full_expense(
                expense_id,
                amount,
                category,
                description,
                expense_date
            )
        elif choice == "0":
            return
        else:
            print("Invalid Choice")
            return
        if result:
            print("Expense Updated Successfully")
        else:
            print("Failed To Update Expense")

    def delete_expense(self):

        self.get_item()
        expense_id = self.get_expense_id()
        expense = get_expense_by_id(expense_id)
        if not expense:
            print("Expense Not Found")
            return
        confirm = input(f"Delete Expense ID {expense_id}? (Y/N): ").strip().upper()
        if confirm != "Y":
            print("Deletion Cancelled")
            return
        result = delete_expense_by_id(expense_id)
        if result:
            print("Expense Deleted Successfully")
    
    def analytics_menu(self):

        while True:
            print("\nAnalytics Menu")
            print("1. Total Spending")
            print("2. Category Wise Spending")
            print("3. Monthly Spending")
            print("4. Yearly Spending")
            print("5. Highest Expense")
            print("6. Lowest Expense")
            print("0. Back")
            choice = input("Enter Choice: ").strip()
            if choice == "1":
                total = get_total_spending()
                print("\nTotal Spending")
                print("-" * 30)
                if total is None:
                    total = 0
                print(f"₹ {total}")
            elif choice == "2":
                result = get_category_wise_spending()
                print("\nCategory Wise Spending")
                print("-" * 30)
                for category, total in result:
                    print(f"{category:<15} ₹{total}")
            elif choice == "3":
                result = get_monthly_spending()
                print("\nMonthly Spending")
                print("-" * 30)
                for month, total in result:
                    print(f"{month:<12} ₹{total}")
            elif choice == "4":
                result = get_yearly_spending()
                print("\nYearly Spending")
                print("-" * 30)
                for year, total in result:
                    print(f"{int(year)} : ₹{total}")
            elif choice == "5":
                expense = get_highest_expense()
                if expense:
                    print("\nHighest Expense")
                    print("-" * 30)
                    print(f"ID          : {expense[0]}")
                    print(f"Amount      : ₹{expense[1]}")
                    print(f"Category    : {expense[2]}")
                    print(f"Description : {expense[3]}")
                    print(f"Date        : {expense[4]}")
            elif choice == "6":
                expense = get_lowest_expense()
                if expense:
                    print("\nLowest Expense")
                    print("-" * 30)
                    print(f"ID          : {expense[0]}")
                    print(f"Amount      : ₹{expense[1]}")
                    print(f"Category    : {expense[2]}")
                    print(f"Description : {expense[3]}")
                    print(f"Date        : {expense[4]}")
            elif choice == "0":
                break
            else:
                print("Invalid Choice")

    def export_csv_file(self):

        file_path = export_csv()
        print("\nCSV Exported Successfully")
        print(f"Location: {file_path}")

if __name__ == "__main__":
    eas = EAS()

