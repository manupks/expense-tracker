import os
import httpx
from typing import List
from datetime import date
from fastapi import FastAPI, Depends
from expenses import monthly_total
from fastapi.exceptions import HTTPException
from supabase import Client
from supabase_connection import get_supabase
from schema import Expense

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status":"ok"}

@app.get("/summary")
async def summary(start_date: date, end_date: date):
    if start_date > end_date:
        raise HTTPException(status_code=400, detail="start_date cannot be after end_date")
    return {"total": monthly_total(expenses, start_date, end_date)}

@app.post("/expenses", status_code=201)
def add_expenses(
    expense: Expense,
    supabase: Client = Depends(get_supabase)
):
    rows = supabase.table("expenses").insert({
        "type": expense.type,
        "date": expense.date.isoformat(),
        "amount": expense.amount,
        "description": expense.description
    }).execute()

    if not rows.data:
        raise HTTPException(status_code=502, detail="Failed to add expense")
    
    return {"status": "success",
            "data": rows.data
}

@app.get("/expenses", status_code=200)
def get_expenses(
    supabase: Client = Depends(get_supabase),
) -> List[Expense]:
    
    rows = (
        supabase.table("expenses")
        .select("type, date, amount, description")
        .execute()
        .data
    )
    return rows