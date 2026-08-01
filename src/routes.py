from fastapi import APIRouter, HTTPException, Query, status

from src.models import Expense
from src.storage import load_expenses, save_expenses
from src.utils import (
    calculate_total,
    expense_exists,
    filter_by_category,
)

router = APIRouter(tags=["Expenses"])


@router.post("/expenses", status_code=status.HTTP_201_CREATED)
def add_expense(expense: Expense):
    """Add a new expense."""

    expenses = load_expenses()

    if expense_exists(expenses, expense.id):
        raise HTTPException(
            status_code=400,
            detail="Expense ID already exists."
        )

    expenses.append(expense.model_dump(mode="json"))
    save_expenses(expenses)

    return {
        "message": "Expense added successfully.",
        "expense": expense
    }


@router.get("/expenses")
def get_expenses(
    category: str | None = Query(default=None)
):
    """Get all expenses or filter by category."""

    expenses = load_expenses()

    if category:
        expenses = filter_by_category(expenses, category)

    return expenses


@router.get("/expenses/total")
def get_total(
    category: str | None = Query(default=None)
):
    """Calculate total expenses."""

    expenses = load_expenses()

    if category:
        expenses = filter_by_category(expenses, category)

    total = calculate_total(expenses)

    if category:
        return {
            "category": category,
            "total": total
        }

    return {
        "total": total
    }


@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    """Delete an expense."""

    expenses = load_expenses()

    updated_expenses = [
        expense
        for expense in expenses
        if expense["id"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        raise HTTPException(
            status_code=404,
            detail="Expense not found."
        )

    save_expenses(updated_expenses)

    return {
        "message": "Expense deleted successfully."
    }