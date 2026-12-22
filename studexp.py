import csv
import os
from datetime import datetime

FILENAME = "expenses.csv"

def initialize_file():
    # Create the CSV file with headers if it doesn't exist yet
    if not os.path.exists(FILENAME):
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Note"])

def add_expense():
    category = input("Enter category (e.g., Food, Travel, Books): ").strip()
    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    note = input("Enter a short note (optional): ").strip()
    date_today = datetime.now().strftime("%Y-%m-%d")

    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date_today, category, amount, note])

    print(f"Saved: ₹{amount:.2f} for {category} on {date_today}")

def view_expenses():
    if not os.path.exists(FILENAME):
        print("No expenses recorded yet.")
        return

    total = 0.0
    print("\n--- Expense History ---")
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        for row in reader:
            if row:
                date, category, amount, note = row
                total += float(amount)
                print(f"{date} | {category}: ₹{float(amount):.2f} ({note})")

    print(f"-----------------------")
    print(f" Total Spent: ₹{total:.2f}")

# Main Program Loop
initialize_file()

while True:
    print("\n=== Student Expense Tracker ===")
    print("1. Add new expense")
    print("2. View all expenses & total")
    print("3. Exit")

    choice = input("Choose an option (1/2/3): ")

    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        print("Exiting Expense Tracker. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
