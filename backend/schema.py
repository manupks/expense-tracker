from pydantic import BaseModel, Field
from datetime import date
from typing import Literal

class Expense(BaseModel):
    type: Literal["debit", "credit"]  # should be either "debit" or "credit"
    date: date
    amount: int = Field(..., gt=0)
    description: str = Field("reason of the expense", min_length=1, max_length=255)