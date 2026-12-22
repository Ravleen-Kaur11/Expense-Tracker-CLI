# Expense-Tracker-CLI

A simple, menu-driven Command-Line Interface (CLI) Expense Tracker built in Python as part of the **Maincrafts Technology Python Programming Internship (Task 2)**. It allows users to log daily expenses, view recorded entries, and calculate total spending using persistent CSV storage.

## Features

- **Add Expenses:** Record new expenses with a description and amount.
- **View All Expenses:** Display all saved expenses in a clean, numbered list.
- **Calculate Total Spent:** Automatically sum all recorded amounts and display the total in ₹ (INR).
- **Persistent CSV Storage:** Saves all data locally in `expenses.csv` so records remain intact between sessions.
- **Input & File Error Handling:** Gracefully handles invalid numeric inputs, empty descriptions, and missing CSV files on first run.

## Tech Stack

- **Language:** Python 3
- **Built-in Modules:** `csv`, `os` (no external libraries required)

## Project Structure

```text
├── expense_tracker.py   # Main Python application script
├── expenses.csv         # Auto-generated CSV file storing expense records
└── README.md            # Project documentation
```

## How to Run

1. **Clone the repository** (or download `expense_tracker.py`):
   ```bash
   git clone https://github.com<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Run the script** using Python 3:
   ```bash
   python expense_tracker.py
   ```
   *(On some systems, use `python3 expense_tracker.py`)*

## Sample Usage

```text
=== Expense Tracker ===
1. Add an expense
2. View all expenses
3. View total spent
4. Exit
Choose an option (1-4): 1
Enter expense description: Coffee
Enter amount: 50
Expense added successfully!

=== Expense Tracker ===
1. Add an expense
2. View all expenses
3. View total spent
4. Exit
Choose an option (1-4): 2

--- Your Expenses ---
1. Item: Coffee | Amount: ₹50.00

=== Expense Tracker ===
1. Add an expense
2. View all expenses
3. View total spent
4. Exit
Choose an option (1-4): 3

Total Expenses: ₹50.00
```

## Key Concepts Practiced

- **File Handling:** Reading and appending data safely with Python's `with open(...)` context manager.
- **CSV Operations:** Using `csv.writer` and `csv.reader` for structured data storage.
- **Modular Functions:** Organizing core logic into reusable functions (`add_expense`, `view_expenses`, `total_expenses`, `main`).
- **Exception Handling:** Preventing crashes using `try/except ValueError` and file existence checks.
