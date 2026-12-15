import json
import os

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    category = input("What category did you spend in?\n")
    amount = float(input("What was the amount spent?\n"))
    date = input("What date? (YYYY-MM-DD)\n")

    expense = {
        "category": category,
        "amount": amount,
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(f"{number}. {expense['date']} | {expense['category']} | ${expense['amount']:.2f}")

def view_totals(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")

def main():
    expenses = load_expenses()
    while True:
        decision = input("What do you want to do today?\n(1) Add Expense\n(2) View Expenses\n(3) View Totals\n(4) Quit\n")
        if decision == "1":
            add_expense(expenses)
        elif decision == "2":
            view_expenses(expenses)
        elif decision == "3":
            view_totals(expenses)
        elif decision == "4":
            break
        else:
            input("Invalid input. (Press enter)")   

if __name__ == "__main__":
    main()