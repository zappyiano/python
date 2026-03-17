'''
Concepts:
Arguments & parameters
Return types from functions
Scope
if-else statements

Write a program that has a function named compute_savings
that accepts two parameters, income and expenses, and
calculates how much money a person can save in a month
after accounting for expenses.
'''

def compute_savings(income=None, expenses=None):
    if not income:
        income = int(input("Please input monthly income: "))

    if not expenses:    
        expenses = int(input("Please input expenses: "))
   
    savings = income - expenses
   
    
    if savings < 1:
        print("You didn't save anything.")
    else:
        print(f"You saved {savings} this month" )  
    return savings

savings = compute_savings()
print("\nsavings:", savings)
compute_savings(income=100, expenses=50)