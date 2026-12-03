print("===============")
print("SPENDSMART  PERSONAL FINANCE ANALYTICS SYSTEM")

print("===============")


NoOfExpenses=int(input("Enter the number of Expenses per day:"))

TotalExpenses=0

spendList=[]
for i in range(NoOfExpenses):

    NameOfExpense=int(input("Enter the Name of Expense:"))
    ExpenseAmount=int(input("Enter the Expense Amount:"))


    spend=[
        NameOfExpense,
        ExpenseAmount,

    ]

    spendList.append(spend)

    TotalExpenses+=ExpenseAmount



for spend in spendList:
    print("NameofExpense:",spend[0])
    print("ExpenseAmount:",spend[1])

print("Total Expenses:",TotalExpenses)