from typing import List


def filter_by_category(expenses: List[dict], category: str):
    """Return expenses that belong to the given category."""
    return [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]


def calculate_total(expenses: List[dict]) -> float:
    """Calculate the total amount of the given expenses."""
    return sum(expense["amount"] for expense in expenses)


def expense_exists(expenses: List[dict], expense_id: int) -> bool:
    """Check whether an expense ID already exists."""
    return any(expense["id"] == expense_id for expense in expenses)