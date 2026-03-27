#!/usr/bin/env python3
"""
Simple Expense Tracker
A command-line tool to track, view, and summarize personal expenses.
"""

import json
import os
from datetime import datetime


DATA_FILE = "expenses.json"


def load_expenses():
    """Load expenses from the JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    """Save expenses to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    """Add a new expense."""
    print("\n--- Add New Expense ---")
    description = input("Description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    try:
        amount = float(input("Amount (KES): ").strip())
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    categories = ["Food", "Transport", "Entertainment", "Health", "Shopping", "Bills", "Other"]
    print("\nCategories:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat}")

    try:
        choice = int(input("Choose category (1-7): ").strip())
        category = categories[choice - 1] if 1 <= choice <= 7 else "Other"
    except (ValueError, IndexError):
        category = "Other"

    expense = {
        "id": len(expenses) + 1,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "description": description,
        "amount": round(amount, 2),
        "category": category,
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"\n✓ Added: {description} — KES {amount:.2f} [{category}]")


def view_expenses(expenses):
    """Display all expenses."""
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    total = 0
    print(f"\n{'ID':<5} {'Date':<18} {'Description':<25} {'Category':<15} {'Amount':>10}")
    print("-" * 75)
    for e in expenses:
        print(f"{e['id']:<5} {e['date']:<18} {e['description'][:24]:<25} {e['category']:<15} KES {e['amount']:>8.2f}")
        total += e["amount"]

    print("-" * 75)
    print(f"{'TOTAL':<58} KES {total:>8.2f}")


def summary_by_category(expenses):
    """Show spending summary grouped by category."""
    print("\n--- Summary by Category ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    grand_total = sum(totals.values())
    print(f"\n{'Category':<20} {'Total':>12} {'% Share':>10}")
    print("-" * 44)
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        pct = (total / grand_total) * 100
        print(f"{cat:<20} KES {total:>8.2f}   {pct:>6.1f}%")
    print("-" * 44)
    print(f"{'TOTAL':<20} KES {grand_total:>8.2f}   100.0%")


def delete_expense(expenses):
    """Delete an expense by ID."""
    print("\n--- Delete Expense ---")
    if not expenses:
        print("No expenses to delete.")
        return

    try:
        expense_id = int(input("Enter expense ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    for i, e in enumerate(expenses):
        if e["id"] == expense_id:
            removed = expenses.pop(i)
            save_expenses(expenses)
            print(f"✓ Deleted: {removed['description']} — KES {removed['amount']:.2f}")
            return

    print(f"No expense found with ID {expense_id}.")


def filter_by_month(expenses):
    """Filter expenses by month."""
    print("\n--- Filter by Month ---")
    month_input = input("Enter month (YYYY-MM, e.g. 2025-03): ").strip()
    filtered = [e for e in expenses if e["date"].startswith(month_input)]

    if not filtered:
        print(f"No expenses found for {month_input}.")
        return

    total = sum(e["amount"] for e in filtered)
    print(f"\n{'ID':<5} {'Date':<18} {'Description':<25} {'Category':<15} {'Amount':>10}")
    print("-" * 75)
    for e in filtered:
        print(f"{e['id']:<5} {e['date']:<18} {e['description'][:24]:<25} {e['category']:<15} KES {e['amount']:>8.2f}")
    print("-" * 75)
    print(f"{'TOTAL for ' + month_input:<58} KES {total:>8.2f}")


def main():
    expenses = load_expenses()
    print("=" * 40)
    print("       💰 EXPENSE TRACKER")
    print("=" * 40)

    while True:
        print("\nMenu:")
        print("  1. Add Expense")
        print("  2. View All Expenses")
        print("  3. Summary by Category")
        print("  4. Filter by Month")
        print("  5. Delete Expense")
        print("  6. Exit")

        choice = input("\nChoose an option (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            summary_by_category(expenses)
        elif choice == "4":
            filter_by_month(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("\nGoodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()