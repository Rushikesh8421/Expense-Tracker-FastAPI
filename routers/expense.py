from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from dependencies import get_db, get_current_user, get_owned_expense
from schemas import ExpenseCreate, ExpenseRead
import models

router = APIRouter()


@router.post("/expenses", status_code=201, response_model=ExpenseRead)
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):

    new_expense = models.Expense(
        amount=expense.amount,
        category=expense.category,
        expense_note=expense.expense_note,
        user_id=current_user.id,
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense


@router.get("/expenses", response_model=list[ExpenseRead])
def get_all_expenses(
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):

    return db.scalars(
        select(models.Expense).where(models.Expense.user_id == current_user.id)
    ).all()


@router.get("/expenses/{expense_id}", response_model=ExpenseRead)
def get_expense_by_id(expense: models.Expense = Depends(get_owned_expense)):

    return expense


@router.put("/expenses/{expense_id}", status_code=201, response_model=ExpenseRead)
def update_expense(
    expense_data: ExpenseCreate,
    expense: models.Expense = Depends(get_owned_expense),
    db: Session = Depends(get_db),
):

    expense.amount = expense_data.amount
    expense.category = expense_data.category
    expense.expense_note = expense_data.expense_note

    db.commit()
    db.refresh(expense)

    return expense


@router.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(
    expense: models.Expense = Depends(get_owned_expense), db: Session = Depends(get_db)
):

    db.delete(expense)
    db.commit()
