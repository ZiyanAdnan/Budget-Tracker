import csv
import os

expenses = []

def load_from_file():
    if os.path.exists("expenses.csv"):
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                expenses.append(row)
        print("Previous expenses loaded.")
    else:
        print("No saved expenses found. Starting fresh.")

def display_expenses():
    if len(expenses) == 0:
        print("No expenses added yet.")
    else:
        print("\nAll expenses:")
        for i, expense in enumerate(expenses):
            print(str(i+1) + ". " + expense[0] + " | $" + expense[1] + " | " + expense[2])

def calculate_total():
    total = 0
    for expense in expenses:
        total += float(expense[1])
    print("\nTotal spent: $" + str(total))

def category_summary():
    summary = {}
    for expense in expenses:
        category = expense[2]
        amount = float(expense[1])
        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount
    print("\nSpending by category:")
    for category, total in summary.items():
        print(category + ": $" + str(total))

def save_to_file():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Amount", "Category"])
        for expense in expenses:
            writer.writerow(expense)
    print("Expenses saved to expenses.csv")

load_from_file()

while True:
    print("\n====== Budget Tracker ======")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View total")
    print("4. View category summary")
    print("5. Save expenses")
    print("6. Quit")
    print("============================")

    choice = input("\nEnter choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        if name.strip() == "":
            print("Expense name cannot be empty. Try again.")
            continue

        amount = input("Enter amount: ")
        try:
            amount = float(amount)
        except ValueError:
            print("Invalid amount. Please enter a number. Try again.")
            continue

        category = input("Enter category: ")
        if category.strip() == "":
            print("Category cannot be empty. Try again.")
            continue

        expenses.append([name, str(amount), category])
        print("You added: " + name + " | $" + str(amount) + " | " + category)

    elif choice == "2":
        display_expenses()

    elif choice == "3":
        calculate_total()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        save_to_file()

    elif choice == "6":
        save_to_file()
        print("Goodbye!")
        break
