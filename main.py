print("================================")
print("SPENDSMART - PERSONAL FINANCE ANALYTICS SYSTEM")
print("================================")

NoOfExpenses = int(input("Enter the number of Expenses per day: "))

TotalExpenses = 0

spendList = []

for i in range(NoOfExpenses):

    print("\nEnter Expense", i + 1)

    NameOfExpense = input("Enter the Name of Expense: ")
    ExpenseAmount = float(input("Enter the Expense Amount: "))

    spend = [
        NameOfExpense,
        ExpenseAmount
    ]

    spendList.append(spend)

    TotalExpenses += ExpenseAmount

print("\n========== DAILY EXPENSE REPORT ==========")

for spend in spendList:
    print("Name of Expense:", spend[0])
    print("Expense Amount:", spend[1])

print("================================")
print("Total Expenses:", TotalExpenses)
print("================================")