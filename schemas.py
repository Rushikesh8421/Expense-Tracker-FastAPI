from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from models import ExpenseCategory

class ExpenseCreate(BaseModel):
    amount: int
    category: ExpenseCategory
    expense_note: str

class ExpenseRead(BaseModel):
    id: int
    amount: int
    category: str
    expense_note: str
    last_modified: datetime = Field(validation_alias="update_ts")

    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=128)

class UserRead(BaseModel):
    id: int
    username: str

    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str