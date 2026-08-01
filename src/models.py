from datetime import date

from pydantic import BaseModel, Field


class Expense(BaseModel):
    id: int = Field(..., gt=0, description="Unique expense ID")
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0, description="Expense amount")
    category: str = Field(..., min_length=1, max_length=50)
    date: date