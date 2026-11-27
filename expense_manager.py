import json
import os
from datetime import date

FILE_NAME = "expenses.json"


def load_expenses():
    """Load saved expenses from JSON file if it exists."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_expenses(expenses):
    """Save the list of expenses to JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    """Prompt the user to add a new expense entry."""
    print("\n--- Add New Expense ---")
    while True:
        try:
            amount = float(input("Enter amount (₹): "))
            if amount <= 0:
                print("Amount must be greater than 0. Try again.")
                continue
            break
        except ValueError:
            print("Please enter a valid number (for example: 150 or 49.50).")

    category = input("Enter category (e.g., Food, Travel, Study, Bills): ").strip().title()
    if not category:
        category = "General"

    expense_date = input(f"Enter date (YYYY-MM-DD) [press Enter for today {date.today()}]: ").strip()
    if not expense_date:
        expense_date = str(date.today())

    note = input("Enter a short note (optional): ").strip()

    new_expense = {
        "date": expense_date,
        "category": category,
        "amount": amount,
        "note": note
    }

    expenses.append(new_expense)
    save_expenses(expenses)
    print("Expense added and saved!")


def print_expense_list(items):
    """Helper function to display a list of expenses with numbering."""
    for index, item in enumerate(items, start=1):
        note_text = f" | Note: {item['note']}" if item["note"] else ""
        print(f"{index}. [{item['date']}] {item['category']} - ₹{item['amount']:.2f}{note_text}")


def view_expenses(expenses):
    """Display all recorded expenses."""
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print_expense_list(expenses)


def filter_by_category(expenses):
    """Filter and display expenses for a chosen category."""
    print("\n--- Filter by Category ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    target_category = input("Enter category name to filter (e.g., Food, Travel): ").strip().lower()
    if not target_category:
        print("Category cannot be empty.")
        return

    matches = [item for item in expenses if item["category"].lower() == target_category]
    if not matches:
        print(f"No expenses found under category '{target_category.title()}'.")
        return

    print_expense_list(matches)
    category_sum = sum(item["amount"] for item in matches)
    print(f"Total for {matches[0]['category']}: ₹{category_sum:.2f}")


def delete_expense(expenses):
    """Delete an expense entry by its displayed number."""
    print("\n--- Delete an Expense ---")
    if not expenses:
        print("No expenses to delete.")
        return

    print_expense_list(expenses)
    try:
        num = int(input("Enter the item number to delete (or 0 to cancel): ").strip())
        if num == 0:
            print("Deletion cancelled.")
            return
        if 1 <= num <= len(expenses):
            removed = expenses.pop(num - 1)
            save_expenses(expenses)
            print(f"Deleted: [{removed['date']}] {removed['category']} - ₹{removed['amount']:.2f}")
        else:
            print("Invalid item number.")
    except ValueError:
        print("Please enter a valid number.")


def show_summary(expenses):
    """Show total spending and breakdown by category."""
    print("\n--- Spending Summary ---")
    if not expenses:
        print("No expenses to summarize yet.")
        return

    total = sum(item["amount"] for item in expenses)
    category_totals = {}

    for item in expenses:
        cat = item["category"]
        category_totals[cat] = category_totals.get(cat, 0) + item["amount"]

    print(f"Total Spent: ₹{total:.2f}")
    print("By Category:")
    for cat, amt in category_totals.items():
        print(f"  - {cat}: ₹{amt:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Personal Expense Manager ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary")
        print("4. Filter by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            filter_by_category(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Goodbye! Your data is saved in expenses.json.")
            break
        else:
            print("Invalid choice. Please enter 1 through 6.")


if __name__ == "__main__":
    main()