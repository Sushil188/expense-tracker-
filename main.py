import json

file = "expenses.json"

def load_expenses():
    try:
        with open(file, "r") as f:
            return json.load(f)
    except:
        return []

def save_expenses(expenses):
    with open(file, "w") as f:
        json.dump(expenses, f)

def add_expense(expenses):
    name = input("Enter expense name: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expenses.append({"name": name, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense added successfully!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
    else:
        for e in expenses:
            print(e["name"], "-", e["category"], "- ₹", e["amount"])

def total_expenses(expenses):
    total = sum(e["amount"] for e in expenses)
    print("Total expenses: ₹", total)

def category_expenses(expenses):
    category = input("Enter category: ").lower()
    total = sum(e["amount"] for e in expenses if e["category"].lower() == category)
    print("Total spending in", category, ": ₹", total)

expenses = load_expenses()

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Category-wise Expenses")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        total_expenses(expenses)
    elif choice == "4":
        category_expenses(expenses)
    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!")