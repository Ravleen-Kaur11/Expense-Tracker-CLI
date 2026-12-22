import csv  # Built-in module to read from and write to CSV files
import os   # Built-in module to check if the CSV file already exists

# Constant variable storing the filename so we don't repeat it everywhere
FILENAME = "expenses.csv"


def add_expense(desc, amount):
    """Appends a new expense (description and amount) to the CSV file."""
    # Open the file in 'a' (append) mode so existing data is not overwritten
    # newline="" prevents Python from adding blank lines between rows on Windows
    with open(FILENAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)          # Create a CSV writer object
        writer.writerow([desc, amount]) # Write the expense as a single row
    print("Expense added successfully!\n")


def view_expenses():
    """Reads all saved expenses from the CSV file and displays them."""
    # Check if the file exists before trying to read it to avoid a crash
    if not os.path.exists(FILENAME):
        print("No expenses recorded yet.\n")
        return

    # Open the file in 'r' (read) mode
    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.reader(f)  # Create a CSV reader object
        rows = list(reader)     # Convert the reader into a list of rows

        # Handle the case where the file exists but is completely empty
        if not rows:
            print("No expenses recorded yet.\n")
            return

        print("\n--- Your Expenses ---")
        # Loop through each row; row[0] is description, row[1] is amount
        for index, row in enumerate(rows, start=1):
            print(f"{index}. Item: {row[0]} | Amount: ₹{float(row[1]):.2f}")
        print()


def total_expenses():
    """Calculates and prints the sum of all recorded expenses."""
    # If no file exists yet, the total spent is simply 0
    if not os.path.exists(FILENAME):
        print("Total Expenses: ₹0.00\n")
        return

    total = 0.0  # Variable to keep a running sum of all amounts

    with open(FILENAME, "r", encoding="utf-8") as f:
        for row in csv.reader(f):
            if row:  # Ensure the row is not empty before reading it
                # CSV data is always read as strings, so convert row[1] to float
                total += float(row[1])

    # :.2f formats the number to always show 2 decimal places (e.g., 150.00)
    print(f"\nTotal Expenses: ₹{total:.2f}\n")


def main():
    """Main function that runs the interactive command-line menu."""
    # Infinite loop keeps the program running until the user chooses to exit
    while True:
        print("=== Expense Tracker ===")
        print("1. Add an expense")
        print("2. View all expenses")
        print("3. View total spent")
        print("4. Exit")

        # .strip() removes accidental spaces before or after the user's input
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            desc = input("Enter expense description: ").strip()
            # Prevent saving an empty description
            if not desc:
                print("Description cannot be empty.\n")
                continue

            # try-except catches errors if the user types text instead of a number
            try:
                amount = float(input("Enter amount: "))
                if amount <= 0:
                    print("Amount must be greater than zero.\n")
                else:
                    add_expense(desc, amount)
            except ValueError:
                print("Invalid amount! Please enter a valid number.\n")

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            print("Exiting Expense Tracker. Goodbye!")
            break  # Breaks out of the while loop to end the program

        else:
            print("Invalid choice. Please enter a number between 1 and 4.\n")


# Standard Python entry point: runs main() only when this file is executed directly
if __name__ == "__main__":
    main()
