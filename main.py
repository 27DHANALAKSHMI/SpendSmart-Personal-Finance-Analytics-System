from dataclasses import dataclass
from datetime import datetime


# Lambda function
calculate_average = lambda total, count: total / count


# Dataclass
@dataclass
class Expense:
    expense_id: str
    expense_name: str
    category: str
    amount: float
    expense_date: str


# Function to accept valid expense amount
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
        expense_date = input("Enter Date (DD-MM-YYYY): ")

        try:
            datetime.strptime(expense_date, "%d-%m-%Y")
            return expense_date

        except ValueError:
            print("Invalid date format!")


# Function to add expense
def add_expense(expenses):

    print("\n--- ADD EXPENSE DETAILS ---")

    expense_id = input("Enter Expense ID: ").strip()

    if not expense_id:
        print("Expense ID cannot be empty.")
        return

    # Check duplicate ID
    for expense in expenses:
        if expense.expense_id == expense_id:
            print("Expense ID already exists!")
            return

    expense_name = input("Enter Expense Name: ").strip()

    if not expense_name:
        print("Expense name cannot be empty.")
        return

    category = input("Enter Expense Category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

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

    print("\nExpense record added successfully!")


# Function to display one expense
def display_expense(expense):

    print("\nExpense ID:", expense.expense_id)
    print("Expense Name:", expense.expense_name)
    print("Category:", expense.category)
    print("Amount:", expense.amount)
    print("Date:", expense.expense_date)

    print("-" * 50)


# Function to view all expenses
def view_expenses(expenses):

    print("\n--- ALL EXPENSE RECORDS ---")

    if not expenses:
        print("No expense records available.")
        return

    for expense in expenses:
        display_expense(expense)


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

            expense_name = input("Enter New Expense Name: ").strip()
            category = input("Enter New Category: ").strip()

            if not expense_name or not category:
                print("Name and category cannot be empty.")
                return

            expense.expense_name = expense_name
            expense.category = category
            expense.amount = get_amount()
            expense.expense_date = get_date()

            print("\nExpense record updated successfully!")
            return

    print("Expense record not found.")


# Function to delete expense
def delete_expense(expenses):

    expense_id = input("\nEnter Expense ID to delete: ").strip()

    for expense in expenses:

        if expense.expense_id == expense_id:

            expenses.remove(expense)

            print("Expense record deleted successfully!")
            return

    print("Expense record not found.")


# Function to display daily report
def daily_report(expenses):

    report_date = get_date()

    result = [
        expense for expense in expenses
        if expense.expense_date == report_date
    ]

    print("\n--- DAILY EXPENSE REPORT ---")

    if not result:
        print("No expenses found for this date.")
        return

    total = sum(expense.amount for expense in result)

    for expense in result:
        display_expense(expense)

    print("Total Daily Expenses:", total)


# Function to display monthly report
def monthly_report(expenses):

    month = input("\nEnter Month (MM-YYYY): ")

    try:
        datetime.strptime(month, "%m-%Y")
    except ValueError:
        print("Invalid month format!")
        return

    result = [
        expense for expense in expenses
        if datetime.strptime(
            expense.expense_date, "%d-%m-%Y"
        ).strftime("%m-%Y") == month
    ]

    print("\n--- MONTHLY EXPENSE REPORT ---")

    if not result:
        print("No expenses found for this month.")
        return

    total = sum(expense.amount for expense in result)

    for expense in result:
        display_expense(expense)

    print("Total Monthly Expenses:", total)


# Function to display expense summary
def expense_summary(expenses):

    if not expenses:
        print("No expense records available.")
        return

    total_expenses = len(expenses)

    total_amount = sum(expense.amount for expense in expenses)

    average_amount = calculate_average(
        total_amount, total_expenses
    )

    highest_expense = max(
        expenses,
        key=lambda expense: expense.amount
    )

    print("\n--- EXPENSE SUMMARY ---")

    print("Total Number of Expenses:", total_expenses)
    print("Total Amount Spent:", total_amount)
    print("Average Expense:", round(average_amount, 2))

    print("\nHighest Expense:")
    print("Name:", highest_expense.expense_name)
    print("Amount:", highest_expense.amount)


# Function to display category-wise expenses
def category_summary(expenses):

    if not expenses:
        print("No expense records available.")
        return

    category_totals = {}

    for expense in expenses:

        category = expense.category

        if category in category_totals:
            category_totals[category] += expense.amount
        else:
            category_totals[category] = expense.amount

    print("\n--- CATEGORY-WISE EXPENSE REPORT ---")

    for category, total in category_totals.items():
        print(category, ":", total)


# Main function
def main():

    expenses = []

    while True:

        print("\n" + "=" * 55)
        print("                 SPENDSMART")
        print("       Personal Finance Analytics System")
        print("=" * 55)

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Daily Expense Report")
        print("7. Monthly Expense Report")
        print("8. Expense Summary")
        print("9. Category-wise Expense Report")
        print("10. Exit")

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
            daily_report(expenses)

        elif choice == "7":
            monthly_report(expenses)

        elif choice == "8":
            expense_summary(expenses)

        elif choice == "9":
            category_summary(expenses)

        elif choice == "10":
            print("\nThank you for using SpendSmart!")
            break

        else:
            print("Invalid choice! Please select 1 to 10.")


# Program execution
if __name__ == "__main__":
    main()