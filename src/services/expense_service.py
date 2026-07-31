from uuid import uuid4

from src.schemas.expense_schema import ExpenseCreate
from src.storage.json_storage import load_expenses, save_expenses


def create_expense(expense: ExpenseCreate) -> dict:
    expenses = load_expenses()

    new_expense = {
        "id": str(uuid4()),
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": expense.date.isoformat(),
    }

    expenses.append(new_expense)

    save_expenses(expenses)

    return new_expense


def get_all_expenses():
    return load_expenses()

def get_expenses_by_category(category: str):
    expenses = load_expenses()

    return [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

def calculate_total(category: str | None = None):
    expenses = load_expenses()

    if category:
        expenses = [
            expense
            for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    total = sum(expense["amount"] for expense in expenses)

    return {
        "category": category,
        "total": total,
    }
def delete_expense(expense_id: str):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            return True

    return False