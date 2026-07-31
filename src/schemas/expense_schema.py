from datetime import date
from uuid import UUID

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    """
    Request model for creating an expense.
    """

    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=1, max_length=50)
    date: date


class ExpenseResponse(BaseModel):
    """
    Response model returned to clients.
    """

    id: UUID
    title: str
    amount: float
    category: str
    date: date