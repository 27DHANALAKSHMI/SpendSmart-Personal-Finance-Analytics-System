from dataclasses import dataclass, asdict
from datetime import datetime
import json
import csv
import pandas as pd

JSON_FILE = "transactions.json"
CSV_FILE = "transactions.csv"

# Lambda function
calculate_average = lambda total, count: total / count if count else 0


# Transaction Dataclass
@dataclass
class Transaction:
    transaction_id: str
    transaction_name: str
    transaction_type: str
    category: str
    amount: float
    transaction_date: str


# Validate transaction amount
def get_amount():
    while True:
        try:
            amount = float(input("Enter Transaction Amount: "))

            if amount > 0:
                return amount

            print("Amount must be greater than zero.")

        except ValueError:
            print("Enter a valid amount.")


# Validate transaction date
def get_date():
    while True:
        date = input("Enter Transaction Date (DD-MM-YYYY): ").strip()

        try:
            datetime.strptime(date, "%d-%m-%Y")
            return date

        except ValueError:
            print("Invalid date. Enter in DD-MM-YYYY format.")


# Validate transaction type
def get_type():
    while True:
        print("1. Income")
        print("2. Expense")

        choice = input("Enter Transaction Type: ").strip()

        if choice == "1":
            return "Income"

        elif choice == "2":
            return "Expense"

        else:
            print("Invalid choice. Enter 1 or 2.")


# Save transactions to JSON
def save_json(transactions):
    try:
        with open(JSON_FILE, "w") as file:
            json.dump(
                [asdict(transaction) for transaction in transactions],
                file,
                indent=4
            )

    except OSError as error:
        print("Error saving JSON file:", error)


# Load transactions from JSON
def load_json():
    try:
        with open(JSON_FILE, "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print("Invalid JSON data format.")
            return []

        transactions = []

        for record in data:
            transactions.append(Transaction(**record))

        print("Transaction records loaded successfully!")
        return transactions

    except FileNotFoundError:
        print("No existing JSON file found. Starting new records.")
        return []

    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []


# Linear search for transaction
def find_transaction(transactions, transaction_id):
    for transaction in transactions:
        if transaction.transaction_id == transaction_id:
            return transaction

    return None


# Add transaction
def add_transaction(transactions):
    print("\n--- ADD TRANSACTION DETAILS ---")

    transaction_id = input("Enter Transaction ID: ").strip()

    if not transaction_id:
        print("Transaction ID cannot be empty.")
        return

    if find_transaction(transactions, transaction_id):
        print("Transaction ID already exists!")
        return

    transaction_name = input("Enter Transaction Name: ").strip()

    if not transaction_name:
        print("Transaction name cannot be empty.")
        return

    transaction_type = get_type()

    category = input("Enter Transaction Category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    amount = get_amount()
    transaction_date = get_date()

    transaction = Transaction(
        transaction_id,
        transaction_name,
        transaction_type,
        category,
        amount,
        transaction_date
    )

    transactions.append(transaction)
    save_json(transactions)

    print("\nTransaction added successfully!")


# Display one transaction
def display_transaction(transaction):
    print("\nTransaction ID:", transaction.transaction_id)
    print("Transaction Name:", transaction.transaction_name)
    print("Transaction Type:", transaction.transaction_type)
    print("Category:", transaction.category)
    print("Amount:", transaction.amount)
    print("Transaction Date:", transaction.transaction_date)
    print("-" * 45)


# View all transactions
def view_transactions(transactions):
    print("\n--- ALL TRANSACTION RECORDS ---")

    if not transactions:
        print("No transaction records available.")
        return

    for transaction in transactions:
        display_transaction(transaction)


# Search transaction
def search_transaction(transactions):
    transaction_id = input(
        "\nEnter Transaction ID to search: "
    ).strip()

    transaction = find_transaction(transactions, transaction_id)

    if transaction:
        print("\nTransaction Found!")
        display_transaction(transaction)

    else:
        print("Transaction record not found.")


# Update transaction
def update_transaction(transactions):
    transaction_id = input(
        "\nEnter Transaction ID to update: "
    ).strip()

    transaction = find_transaction(transactions, transaction_id)

    if not transaction:
        print("Transaction record not found.")
        return

    print("\nTransaction Found!")
    display_transaction(transaction)

    transaction_name = input(
        "Enter New Transaction Name: "
    ).strip()

    if not transaction_name:
        print("Transaction name cannot be empty.")
        return

    transaction_type = get_type()

    category = input("Enter New Category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    amount = get_amount()
    transaction_date = get_date()

    transaction.transaction_name = transaction_name
    transaction.transaction_type = transaction_type
    transaction.category = category
    transaction.amount = amount
    transaction.transaction_date = transaction_date

    save_json(transactions)

    print("\nTransaction updated successfully!")


# Delete transaction
def delete_transaction(transactions):
    transaction_id = input(
        "\nEnter Transaction ID to delete: "
    ).strip()

    transaction = find_transaction(transactions, transaction_id)

    if transaction:
        transactions.remove(transaction)
        save_json(transactions)

        print("Transaction deleted successfully!")

    else:
        print("Transaction record not found.")


# Financial summary and budget analysis
def financial_summary(transactions):
    if not transactions:
        print("No transaction records available.")
        return

    income = sum(
        t.amount for t in transactions
        if t.transaction_type == "Income"
    )

    expenses = sum(
        t.amount for t in transactions
        if t.transaction_type == "Expense"
    )

    savings = income - expenses

    expense_records = [
        t for t in transactions
        if t.transaction_type == "Expense"
    ]

    average_expense = calculate_average(
        expenses, len(expense_records)
    )

    print("\n========== FINANCIAL SUMMARY ==========")
    print("Total Income:", round(income, 2))
    print("Total Expenses:", round(expenses, 2))
    print("Remaining Balance:", round(savings, 2))
    print("Average Expense:", round(average_expense, 2))

    if expense_records:
        highest_expense = max(
            expense_records,
            key=lambda t: t.amount
        )

        print("\nHighest Expense:")
        print("Name:", highest_expense.transaction_name)
        print("Amount:", highest_expense.amount)

    print("\n--- CATEGORY-WISE EXPENSE ANALYSIS ---")

    categories = {}

    for transaction in expense_records:
        categories[transaction.category] = (
            categories.get(transaction.category, 0)
            + transaction.amount
        )

    if categories:
        for category, amount in categories.items():
            print(category, ":", round(amount, 2))
    else:
        print("No expense records available.")

    print("\n--- BUDGET ANALYSIS ---")

    try:
        budget = float(input("Enter Your Budget Amount: "))

        if budget <= 0:
            print("Budget must be greater than zero.")
            return

        remaining_budget = budget - expenses

        print("Total Budget:", round(budget, 2))
        print("Total Expenses:", round(expenses, 2))
        print("Remaining Budget:", round(remaining_budget, 2))

        if remaining_budget < 0:
            print("Budget Exceeded!")

        else:
            print("You are within your budget.")

    except ValueError:
        print("Enter a valid budget amount.")


# Daily and monthly reports
def financial_reports(transactions):
    if not transactions:
        print("No transaction records available.")
        return

    print("\n1. Daily Financial Report")
    print("2. Monthly Financial Report")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        report_date = get_date()

        records = [
            t for t in transactions
            if t.transaction_date == report_date
        ]

        title = "DAILY FINANCIAL REPORT"

    elif choice == "2":
        while True:
            month = input(
                "Enter Month and Year (MM-YYYY): "
            ).strip()

            try:
                datetime.strptime(month, "%m-%Y")
                break

            except ValueError:
                print("Enter month and year in MM-YYYY format.")

        records = [
            t for t in transactions
            if datetime.strptime(
                t.transaction_date, "%d-%m-%Y"
            ).strftime("%m-%Y") == month
        ]

        title = "MONTHLY FINANCIAL REPORT"

    else:
        print("Invalid choice!")
        return

    print("\n==========", title, "==========")

    if not records:
        print("No transactions found for the selected period.")
        return

    income = sum(
        t.amount for t in records
        if t.transaction_type == "Income"
    )

    expenses = sum(
        t.amount for t in records
        if t.transaction_type == "Expense"
    )

    print("\nTransaction Details:")

    for transaction in records:
        display_transaction(transaction)

    print("Total Income:", round(income, 2))
    print("Total Expenses:", round(expenses, 2))
    print("Remaining Balance:", round(income - expenses, 2))


# Export transaction records to CSV
def export_csv(transactions):
    if not transactions:
        print("No transaction records available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "transaction_id",
                "transaction_name",
                "transaction_type",
                "category",
                "amount",
                "transaction_date"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for transaction in transactions:
                writer.writerow(asdict(transaction))

        print("Transaction dataset exported to CSV successfully!")

    except OSError as error:
        print("Error exporting CSV file:", error)


# View CSV or JSON dataset using Pandas
def view_dataset():
    print("\n1. View CSV Dataset")
    print("2. View JSON Dataset")

    choice = input("Enter your choice: ").strip()

    try:
        if choice == "1":
            df = pd.read_csv(CSV_FILE)
            title = "TRANSACTION DATASET FROM CSV"

        elif choice == "2":
            df = pd.read_json(JSON_FILE)
            title = "TRANSACTION DATASET FROM JSON"

        else:
            print("Invalid choice!")
            return

        print("\n---", title, "---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nDataset Shape:", df.shape)

    except FileNotFoundError:
        print("File not found. Check whether the dataset exists.")

    except (ValueError, TypeError, pd.errors.ParserError) as error:
        print("Error reading dataset:", error)


# Identify and remove duplicate records
def remove_duplicates():
    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- DUPLICATE RECORD ANALYSIS ---")

        duplicates = df[
            df.duplicated(subset=["transaction_id"])
        ]

        print("\nDuplicate Records:")
        print(duplicates)

        print("\nTotal Duplicate Records:", len(duplicates))

        cleaned_df = df.drop_duplicates(
            subset=["transaction_id"],
            keep="first"
        )

        print("\n--- CLEANED DATASET ---")
        print(cleaned_df)

        print("\nRecords after removing duplicates:", len(cleaned_df))

        cleaned_df.to_csv(CSV_FILE, index=False)

        print("\nCleaned dataset saved successfully!")

    except FileNotFoundError:
        print("CSV file not found. Export the dataset first.")

    except (ValueError, KeyError, pd.errors.ParserError) as error:
        print("Error processing dataset:", error)


# Main function
def main():

    transactions = load_json()

    while True:

        print("\n" + "=" * 55)
        print("                 SPENDSMART")
        print("       PERSONAL FINANCE ANALYTICS SYSTEM")
        print("=" * 55)

        print("1. Add Transaction Details")
        print("2. View All Transactions")
        print("3. Search Transaction by ID")
        print("4. Update Transaction Details")
        print("5. Delete Transaction Record")
        print("6. Display Financial Summary")
        print("7. Display Daily and Monthly Reports")
        print("8. Export Transaction Dataset to CSV")
        print("9. View Dataset using Pandas")
        print("10. Remove Duplicate Records")
        print("11. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_transaction(transactions)

        elif choice == "2":
            view_transactions(transactions)

        elif choice == "3":
            search_transaction(transactions)

        elif choice == "4":
            update_transaction(transactions)

        elif choice == "5":
            delete_transaction(transactions)

        elif choice == "6":
            financial_summary(transactions)

        elif choice == "7":
            financial_reports(transactions)

        elif choice == "8":
            export_csv(transactions)

        elif choice == "9":
            view_dataset()

        elif choice == "10":
            remove_duplicates()

        elif choice == "11":
            print("\nThank you for using SpendSmart!")
            break

        else:
            print("Invalid choice! Please select 1 to 11.")


# Program execution
if __name__ == "__main__":
    main()