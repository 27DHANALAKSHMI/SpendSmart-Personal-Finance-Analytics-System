from dataclasses import dataclass, asdict
from datetime import datetime
import csv
import json
import pandas as pd
import matplotlib.pyplot as plt


# File names
JSON_FILE = "expenses.json"
CSV_FILE = "expenses.csv"


# Lambda functions
calculate_average = lambda total, count: total / count


# Dataclass
@dataclass
class Expense:
    expense_id: str
    expense_name: str
    category: str
    amount: float
    expense_date: str


# Function to validate expense amount
def get_amount():
    while True:
        try:
            amount = float(input("Enter Expense Amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return amount

        except ValueError:
            print("Invalid input! Enter a number.")


# Function to validate date
def get_date():
    while True:
        expense_date = input(
            "Enter Date (DD-MM-YYYY): "
        ).strip()

        try:
            datetime.strptime(expense_date, "%d-%m-%Y")
            return expense_date

        except ValueError:
            print("Invalid date format! Enter DD-MM-YYYY.")


# Function to calculate expense status
def get_status(amount):
    if amount >= 5000:
        return "High Expense"
    elif amount >= 1000:
        return "Moderate Expense"
    else:
        return "Low Expense"


# Function to save expenses in JSON
def save_json(expenses):
    try:
        expense_data = [asdict(expense) for expense in expenses]

        with open(JSON_FILE, "w") as file:
            json.dump(expense_data, file, indent=4)

        print("Expense records saved successfully!")

    except OSError as error:
        print("Error saving JSON file:", error)


# Function to load expenses from JSON
def load_json():
    try:
        with open(JSON_FILE, "r") as file:
            expense_data = json.load(file)

        expenses = []

        for record in expense_data:
            expense = Expense(**record)
            expenses.append(expense)

        print("Expense records loaded successfully!")
        return expenses

    except FileNotFoundError:
        print("No existing expense file found.")
        return []

    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []


# Function to generate next expense ID
def generate_id(expenses):
    if not expenses:
        return "1"

    ids = [int(expense.expense_id) for expense in expenses]

    return str(max(ids) + 1)


# Function to add expenses
def add_expense(expenses):
    print("\n--- ADD EXPENSE DETAILS ---")

    try:
        n = int(input("Enter number of expenses to add: "))

        if n <= 0:
            print("Enter at least one expense.")
            return

    except ValueError:
        print("Enter a valid number.")
        return

    for i in range(n):

        print(f"\nEnter Expense {i + 1} Details")

        expense_id = generate_id(expenses)

        expense_name = input("Enter Expense Name: ").strip()

        while not expense_name:
            print("Expense name cannot be empty.")
            expense_name = input("Enter Expense Name: ").strip()

        category = input("Enter Expense Category: ").strip()

        while not category:
            print("Category cannot be empty.")
            category = input("Enter Expense Category: ").strip()

        amount = get_amount()

        expense_date = get_date()

        expense = Expense(
            expense_id,
            expense_name,
            category,
            amount,
            expense_date
        )

        expenses.append(expense)

        print("Expense added successfully!")

    save_json(expenses)


# Function to display one expense
def display_expense(expense):

    print("\nExpense ID:", expense.expense_id)
    print("Expense Name:", expense.expense_name)
    print("Category:", expense.category)
    print("Amount:", expense.amount)
    print("Date:", expense.expense_date)
    print("Status:", get_status(expense.amount))
    print("-" * 40)


# Function to view all expenses
def view_expenses(expenses):

    print("\n--- ALL EXPENSE RECORDS ---")

    if not expenses:
        print("No expense records available.")
        return

    for expense in expenses:
        display_expense(expense)

    total = sum(expense.amount for expense in expenses)

    print("Total Expenses:", round(total, 2))


# Function to search expense
def search_expense(expenses):

    expense_id = input("\nEnter Expense ID to search: ").strip()

    for expense in expenses:

        if expense.expense_id == expense_id:
            print("\nExpense Found!")
            display_expense(expense)
            return

    print("Expense record not found.")


# Function to update expense
def update_expense(expenses):

    expense_id = input("\nEnter Expense ID to update: ").strip()

    for expense in expenses:

        if expense.expense_id == expense_id:

            print("\nExpense Found!")

            expense.expense_name = input(
                "Enter New Expense Name: "
            ).strip()

            if not expense.expense_name:
                print("Name cannot be empty.")
                return

            expense.category = input(
                "Enter New Category: "
            ).strip()

            if not expense.category:
                print("Category cannot be empty.")
                return

            expense.amount = get_amount()
            expense.expense_date = get_date()

            save_json(expenses)

            print("Expense updated successfully!")
            return

    print("Expense record not found.")


# Function to delete expense
def delete_expense(expenses):

    expense_id = input("\nEnter Expense ID to delete: ").strip()

    for expense in expenses:

        if expense.expense_id == expense_id:

            expenses.remove(expense)

            save_json(expenses)

            print("Expense deleted successfully!")
            return

    print("Expense record not found.")


# Function to display daily report
def daily_report(expenses):

    date = get_date()

    daily_expenses = [
        expense for expense in expenses
        if expense.expense_date == date
    ]

    print("\n--- DAILY EXPENSE REPORT ---")

    if not daily_expenses:
        print("No expenses found for this date.")
        return

    total = sum(expense.amount for expense in daily_expenses)

    for expense in daily_expenses:
        display_expense(expense)

    print("Number of Expenses:", len(daily_expenses))
    print("Daily Total:", round(total, 2))


# Function to display monthly report
def monthly_report(expenses):

    month = input("Enter Month and Year (MM-YYYY): ").strip()

    try:
        datetime.strptime(month, "%m-%Y")
    except ValueError:
        print("Invalid month format!")
        return

    monthly_expenses = [
        expense for expense in expenses
        if expense.expense_date[3:] == month
    ]

    print("\n--- MONTHLY EXPENSE REPORT ---")

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    total = sum(expense.amount for expense in monthly_expenses)

    for expense in monthly_expenses:
        display_expense(expense)

    average = calculate_average(total, len(monthly_expenses))

    print("Number of Expenses:", len(monthly_expenses))
    print("Monthly Total:", round(total, 2))
    print("Average Expense:", round(average, 2))


# Function to display category-wise summary
def category_summary(expenses):

    if not expenses:
        print("No expense records available.")
        return

    category_totals = {}

    for expense in expenses:

        category = expense.category

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += expense.amount

    print("\n--- CATEGORY-WISE EXPENSE SUMMARY ---")

    for category, total in category_totals.items():
        print(category, ":", round(total, 2))


# Function to display overall expense summary
def expense_summary(expenses):

    if not expenses:
        print("No expense records available.")
        return

    total = sum(expense.amount for expense in expenses)

    average = calculate_average(total, len(expenses))

    highest = max(expenses, key=lambda expense: expense.amount)

    lowest = min(expenses, key=lambda expense: expense.amount)

    print("\n--- EXPENSE SUMMARY ---")

    print("Total Number of Expenses:", len(expenses))
    print("Total Expenses:", round(total, 2))
    print("Average Expense:", round(average, 2))

    print("\nHighest Expense:")
    display_expense(highest)

    print("\nLowest Expense:")
    display_expense(lowest)


# Function to export expenses to CSV
def export_csv(expenses):

    if not expenses:
        print("No expense records available.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "Expense_ID",
                "Expense_Name",
                "Category",
                "Amount",
                "Expense_Date"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for expense in expenses:

                record = {
                    "Expense_ID": expense.expense_id,
                    "Expense_Name": expense.expense_name,
                    "Category": expense.category,
                    "Amount": expense.amount,
                    "Expense_Date": expense.expense_date
                }

                writer.writerow(record)

        print("Expense dataset exported to CSV successfully!")

    except OSError as error:
        print("Error exporting CSV:", error)


# Function to view CSV using Pandas
def view_csv_dataset():

    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- EXPENSE DATASET FROM CSV ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("CSV file not found. Export dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV:", error)


# Function to view JSON using Pandas
def view_json_dataset():

    try:
        df = pd.read_json(JSON_FILE)

        print("\n--- EXPENSE DATASET FROM JSON ---")
        print(df)

        print("\nTotal Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON:", error)


# Function to identify duplicate expenses in CSV
def remove_duplicates():

    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- DUPLICATE EXPENSE ANALYSIS ---")

        duplicates = df[df.duplicated(
            subset=["Expense_Name", "Category", "Amount", "Expense_Date"]
        )]

        print("\nDuplicate Records:")
        print(duplicates)

        print("\nTotal Duplicate Records:", len(duplicates))

        cleaned_df = df.drop_duplicates(
            subset=[
                "Expense_Name",
                "Category",
                "Amount",
                "Expense_Date"
            ],
            keep="first"
        )

        print("\n--- CLEANED DATASET ---")
        print(cleaned_df)

        print("\nRecords after removing duplicates:", len(cleaned_df))

    except FileNotFoundError:
        print("CSV file not found. Export dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV:", error)


# Function to create expense line chart
def expense_line_chart(expenses):

    if not expenses:
        print("No expense records available.")
        return

    df = pd.DataFrame([asdict(expense) for expense in expenses])

    df = df.sort_values(
        by="expense_date",
        key=lambda dates: pd.to_datetime(
            dates, format="%d-%m-%Y"
        )
    )

    daily_totals = df.groupby("expense_date")["amount"].sum()

    if daily_totals.empty:
        print("No data available for chart.")
        return

    daily_totals.plot(
        kind="line",
        marker="o",
        color="green",
        linewidth=2,
        label="Daily Expenses"
    )

    plt.title("Daily Expense Analysis")
    plt.xlabel("Expense Date")
    plt.ylabel("Total Amount")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# Function to create category-wise bar chart
def category_bar_chart(expenses):

    if not expenses:
        print("No expense records available.")
        return

    df = pd.DataFrame([asdict(expense) for expense in expenses])

    category_totals = df.groupby("category")["amount"].sum()

    category_totals.plot(
        kind="bar",
        color="orange",
        label="Category Expenses"
    )

    plt.title("Category-wise Expense Analysis")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Amount")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()


# Expense Management submenu
def expense_management_menu(expenses):

    while True:

        print("\n--- EXPENSE MANAGEMENT ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            search_expense(expenses)

        elif choice == "4":
            update_expense(expenses)

        elif choice == "5":
            delete_expense(expenses)

        elif choice == "6":
            break

        else:
            print("Invalid choice! Select 1 to 6.")


# Data Management submenu
def data_management_menu(expenses):

    while True:

        print("\n--- DATA MANAGEMENT ---")
        print("1. Save Expenses to JSON")
        print("2. Load Expenses from JSON")
        print("3. Export Expenses to CSV")
        print("4. View CSV Dataset using Pandas")
        print("5. View JSON Dataset using Pandas")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            save_json(expenses)

        elif choice == "2":
            loaded_expenses = load_json()
            expenses.clear()
            expenses.extend(loaded_expenses)

        elif choice == "3":
            export_csv(expenses)

        elif choice == "4":
            view_csv_dataset()

        elif choice == "5":
            view_json_dataset()

        elif choice == "6":
            break

        else:
            print("Invalid choice! Select 1 to 6.")


# Data Processing submenu
def data_processing_menu(expenses):

    while True:

        print("\n--- DATA PROCESSING ---")
        print("1. Identify Duplicate Expenses")
        print("2. Category-wise Expense Summary")
        print("3. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            remove_duplicates()

        elif choice == "2":
            category_summary(expenses)

        elif choice == "3":
            break

        else:
            print("Invalid choice! Select 1 to 3.")


# Data Visualization submenu
def data_visualization_menu(expenses):

    while True:

        print("\n--- DATA VISUALIZATION ---")
        print("1. Daily Expense Line Chart")
        print("2. Category-wise Expense Bar Chart")
        print("3. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            expense_line_chart(expenses)

        elif choice == "2":
            category_bar_chart(expenses)

        elif choice == "3":
            break

        else:
            print("Invalid choice! Select 1 to 3.")


# Reports submenu
def reports_menu(expenses):

    while True:

        print("\n--- EXPENSE REPORTS ---")
        print("1. Daily Expense Report")
        print("2. Monthly Expense Report")
        print("3. Overall Expense Summary")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            daily_report(expenses)

        elif choice == "2":
            monthly_report(expenses)

        elif choice == "3":
            expense_summary(expenses)

        elif choice == "4":
            break

        else:
            print("Invalid choice! Select 1 to 4.")


# Main function
def main():

    expenses = load_json()

    while True:

        print("\n" + "=" * 55)
        print("                 SPENDSMART")
        print("       PERSONAL FINANCE ANALYTICS SYSTEM")
        print("=" * 55)

        print("1. Expense Management")
        print("2. Data Management")
        print("3. Data Processing")
        print("4. Data Visualization")
        print("5. Expense Reports")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            expense_management_menu(expenses)

        elif choice == "2":
            data_management_menu(expenses)

        elif choice == "3":
            data_processing_menu(expenses)

        elif choice == "4":
            data_visualization_menu(expenses)

        elif choice == "5":
            reports_menu(expenses)

        elif choice == "6":
            save_json(expenses)
            print("\nThank you for using SpendSmart!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Program execution
if __name__ == "__main__":
    main()