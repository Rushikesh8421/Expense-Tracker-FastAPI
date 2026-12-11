from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from dependencies import get_db, get_current_user, get_owned_expense
from schemas import ExpenseCreate, ExpenseRead
import models

router = APIRouter()

@router.post("/expenses", status_code=201, response_model=ExpenseRead)
def create_expense(
    expense: ExpenseRead, 
    db: Session = get_db(),
    current_user: models.User = Depends(get_current_user)
    ):

    new_expense = models.Expense(
        amount = expense.amount,
        category = expense.category,
        expense_note = expense.expense_note,
        user_id = current_user.id,
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense






