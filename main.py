print("================================")
print("SPENDSMART - PERSONAL FINANCE ANALYTICS SYSTEM")
print("================================")

# Accepting number of expenses
NoOfExpenses = int(input("Enter the number of Expenses per day: "))

# Initializing total expenses
TotalExpenses = 0

# Creating an empty list
spendList = []

# Collecting expense details
for i in range(NoOfExpenses):

    print("\nEnter Expense", i + 1)

    NameOfExpense = input("Enter the Name of Expense: ")
    ExpenseAmount = float(input("Enter the Expense Amount: "))

    # Storing expense details in a list
    spend = [
        NameOfExpense,
        ExpenseAmount
    ]

    spendList.append(spend)

    # Calculating total expenses
    TotalExpenses += ExpenseAmount

# Displaying expense details
print("\n========== EXPENSE DETAILS ==========")

for spend in spendList:
    print("Name of Expense:", spend[0])
    print("Expense Amount:", spend[1])
    print("--------------------------------")

# Calculating average expense
AverageExpense = TotalExpenses / NoOfExpenses

# Displaying final report
print("\n========== EXPENSE REPORT ==========")
print("Total Expenses:", TotalExpenses)
print("Average Expense:", AverageExpense)

print("================================")
print("THANK YOU FOR USING SPENDSMART")
print("================================")