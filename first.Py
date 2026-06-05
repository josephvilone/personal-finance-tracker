import csv
import os

FILE_NAME = "transactions.csv"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Type", "Category", "Amount"])


def add_transaction(transaction_type):
    category = input("Category: ")
    amount = float(input("Amount: £"))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([transaction_type, category, amount])

    print("Transaction added successfully.")


def view_transactions():
    print("\n--- Transactions ---")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print("\t".join(row))


def calculate_balance():
    income = 0
    expenses = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = float(row["Amount"])

            if row["Type"] == "Income":
                income += amount
            else:
                expenses += amount

    balance = income - expenses

    print("\n--- Summary ---")
    print(f"Total Income: £{income:.2f}")
    print(f"Total Expenses: £{expenses:.2f}")
    print(f"Balance: £{balance:.2f}")


while True:
    print("\n===== Personal Finance Tracker =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. View Balance")
    print("5. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        add_transaction("Income")

    elif choice == "2":
        add_transaction("Expense")

    elif choice == "3":
        view_transactions()

    elif choice == "4":
        calculate_balance()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")