import csv
import json
import os

expenses = []

# Load data from JSON if available
if os.path.exists("expenses.json"):
    with open("expenses.json", "r") as file:
        expenses = json.load(file)


def add_expense():
    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Description": description
    }

    expenses.append(expense)
    print("\nExpense Added Successfully!\n")


def view_expenses():
    if not expenses:
        print("\nNo Expenses Found.\n")
        return

    print("\n------ Expense List ------")
    total = 0

    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. Date: {exp['Date']}")
        print(f"   Category: {exp['Category']}")
        print(f"   Amount: ₹{exp['Amount']}")
        print(f"   Description: {exp['Description']}")
        print("------------------------")
        total += exp["Amount"]

    print(f"Total Expense = ₹{total}\n")


def save_csv():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Date", "Category", "Amount", "Description"]
        )
        writer.writeheader()
        writer.writerows(expenses)

    print("Saved to expenses.csv")


def save_json():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

    print("Saved to expenses.json")


while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Save Data")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        save_csv()
        save_json()

    elif choice == "4":
        save_csv()
        save_json()
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")