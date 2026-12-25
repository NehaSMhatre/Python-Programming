import csv
import os
import calendar
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"
REPORT_MONTH = "2026-12"

# 15 sample expenses for December 2026
sample_expenses = [
    {"date": "2026-12-01", "category": "Food", "amount": 150},
    {"date": "2026-12-02", "category": "Travel", "amount": 80},
    {"date": "2026-12-03", "category": "Food", "amount": 250},
    {"date": "2026-12-04", "category": "Shopping", "amount": 600},
    {"date": "2026-12-05", "category": "Education", "amount": 400},
    {"date": "2026-12-06", "category": "Food", "amount": 120},
    {"date": "2026-12-07", "category": "Travel", "amount": 100},
    {"date": "2026-12-08", "category": "Entertainment", "amount": 300},
    {"date": "2026-12-09", "category": "Food", "amount": 200},
    {"date": "2026-12-10", "category": "Bills", "amount": 750},
    {"date": "2026-12-11", "category": "Travel", "amount": 90},
    {"date": "2026-12-12", "category": "Shopping", "amount": 350},
    {"date": "2026-12-13", "category": "Food", "amount": 180},
    {"date": "2026-12-14", "category": "Education", "amount": 250},
    {"date": "2026-12-15", "category": "Entertainment", "amount": 200}
]

def load_expenses():
    if not os.path.exists(FILE_NAME):
        print("No existing CSV file found. Creating sample data.")
        save_expenses(sample_expenses)
        return sample_expenses.copy()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        expenses = []
        for row in reader:
            expenses.append({
                "date": row["date"],
                "category": row["category"],
                "amount": float(row["amount"])
            })
    return expenses

def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["date", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)
    print("Expenses saved successfully to", FILE_NAME)

def add_expense(expenses):
    print("\\n--- Add New Expense ---")
    try:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        datetime.strptime(date, "%Y-%m-%d")
        category = input("Enter category: ").strip().title()
        if not category:
            print("Category cannot be empty.")
            return
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        expense = {"date": date, "category": category, "amount": amount}
        expenses.append(expense)
        save_expenses(expenses)
        print("Expense added successfully!")
    except ValueError:
        print("Invalid date or amount. Please try again.")

def view_expenses(expenses):
    print("\\n--- All Expenses ---")
    if not expenses:
        print("No expenses available.")
        return
    print(f"{'Date':<15} {'Category':<18} {'Amount (Rs.)':>14}")
    print("-" * 50)
    for expense in expenses:
        print(f"{expense['date']:<15} {expense['category']:<18} "
              f"{expense['amount']:>14.2f}")

def category_summary(expenses):
    print("\\n--- Category-wise Spending ---")
    totals = defaultdict(float)
    for expense in expenses:
        totals[expense["category"]] += expense["amount"]
    if not totals:
        print("No expenses available.")
        return
    for category, total in sorted(totals.items()):
        print(f"{category:<18} Rs. {total:.2f}")

def monthly_summary(expenses):
    print(f"\\n--- Monthly Summary: {REPORT_MONTH} ---")
    monthly_expenses = [
        e for e in expenses if e["date"].startswith(REPORT_MONTH)
    ]
    if not monthly_expenses:
        print("No expenses found for this month.")
        return
    total_spent = sum(e["amount"] for e in monthly_expenses)
    category_totals = defaultdict(float)
    for expense in monthly_expenses:
        category_totals[expense["category"]] += expense["amount"]
    highest_category = max(category_totals, key=category_totals.get)
    year, month = map(int, REPORT_MONTH.split("-"))
    days_in_month = calendar.monthrange(year, month)[1]
    average_per_day = total_spent / days_in_month
    print("Number of expenses:", len(monthly_expenses))
    print(f"Total spent: Rs. {total_spent:.2f}")
    print(f"Highest spending category: {highest_category} "
          f"(Rs. {category_totals[highest_category]:.2f})")
    print(f"Average spending per calendar day: Rs. {average_per_day:.2f}")

def main():
    expenses = load_expenses()
    print("\\n================================")
    print("       PERSONAL EXPENSE TRACKER")
    print("================================")
    while True:
        print("\\n1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Monthly Summary")
        print("5. Exit")
        choice = input("\\nEnter your choice (1-5): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            category_summary(expenses)
        elif choice == "4":
            monthly_summary(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

main()
