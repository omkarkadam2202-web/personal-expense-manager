# Personal Expense Manager (Python CLI)

A command-line personal expense tracking application built with **Python** that stores transactions persistently in a local JSON file (`expenses.json`).

## Features
- **Add Expenses:** Record amount (`₹`), category, date (defaults to today's date), and an optional note with input validation.
- **View All Expenses:** Display all recorded transactions in a numbered list.
- **Spending Summary:** View overall total spending alongside a category-wise breakdown.
- **Filter by Category:** Filter expenses by a specific category (case-insensitive) and view the category subtotal.
- **Delete Expense:** Remove an entry by its list number and automatically update `expenses.json`.
- **Persistent Storage:** Automatically creates and updates `expenses.json` across sessions.

## Tech Stack
- **Language:** Python 3
- **Standard Library Modules:** `json`, `os`, `datetime`

## How to Run
1. Clone or download this repository and open the folder in VS Code or a terminal.
2. Run the script:
   ```bash
   python expense_manager.py