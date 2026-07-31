from fastapi import APIRouter, Query

from src.schemas.expense_schema import ExpenseCreate
from src.services.expense_service import (
    create_expense,
    get_all_expenses,
    get_expenses_by_category,
    calculate_total,
)

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"],
)


@router.post("/", status_code=201)
def add_expense(expense: ExpenseCreate):
    created_expense = create_expense(expense)

    return {
        "success": True,
        "message": "Expense added successfully",
        "data": created_expense,
    }


@router.get("/")
def view_expenses(category: str | None = Query(default=None)):
    if category:
        expenses = get_expenses_by_category(category)
    else:
        expenses = get_all_expenses()

    return {
        "success": True,
        "count": len(expenses),
        "data": expenses,
    }

@router.get("/summary")
def expense_summary(category: str | None = Query(default=None)):
    summary = calculate_total(category)

    return {
        "success": True,
        "data": summary,
    }