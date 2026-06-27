import csv
import os

FILE_NAME = "transactions.csv"


# Create CSV file if it doesn't exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Type", "Category", "Amount"])


# Add transaction
def add_transaction(transaction_type):
    category = input("Enter category: ")
    amount = float(input("Enter amount: ₹"))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([transaction_type, category, amount])

    print("Transaction added successfully!\n")


# View all transactions
def view_transactions():
    print("\n----- Transactions -----")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            print(f"{row[0]:8} | {row[1]:15} | ₹{row[2]}")

    print()


# Calculate balance
def calculate_balance():
    income = 0
    expense = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0] == "Income":
                income += float(row[2])
            else:
                expense += float(row[2])

    print("\n------ Summary ------")
    print(f"Total Income : ₹{income:.2f}")
    print(f"Total Expense: ₹{expense:.2f}")
    print(f"Balance      : ₹{income - expense:.2f}\n")


def main():
    initialize_file()

    while True:
        print("========== Personal Finance Tracker ==========")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_transaction("Income")

        elif choice == "2":
            add_transaction("Expense")

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            calculate_balance()

        elif choice == "5":
            print("Thank you for using Finance Tracker!")
            break

        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    main()