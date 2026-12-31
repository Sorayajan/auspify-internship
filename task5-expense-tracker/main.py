from datetime import date
import csv
import os

expenses = []
def add_expense():
     while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Please type a number, like 12.50")
     category = input("Category(food, transport, study): ")

     expense = {
        "date": str(date.today()),
        "amount" : amount,
        "category" :category
    }

     expenses.append(expense)
     print(expense)

     file_exists = os.path.exists("expenses.csv")
     with open("expenses.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "amount", "category"])
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense)
     print("Saved!")

def monthly_report():
    if not os.path.exists("expenses.csv"):
        print("No expenses yet")
        return
    month = input(" Month(YYYY-MM):" )
    totals = {}

    with open("expenses.csv", "r", newline="") as file:
        for row in csv.DictReader(file):
            if row["date"].startswith(month):
                category= row["category"]
                totals[category] = totals.get(category,0)+ float(row["amount"])

    for category, total in totals.items():
        print(f"{category}: {total:.2f} ")
    print(f"Total: {sum(totals.values()):.2f}")
    

while True:
    print("1.Add expense 2.Monthly Report 3. Quit")
    choice = input("Choose: ")

    if choice== "1":
        add_expense()
    elif choice =="2":
        monthly_report()
    elif choice== "3":
        break
    else:
        print("Not available yet")

