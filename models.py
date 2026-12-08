from sqlalchemy import ForeignKey, String, Text, Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
import enum
from datetime import datetime
from database import Base


class TimestampMixin:
    create_ts: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    update_ts: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class User(TimestampMixin, Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String)


class ExpenseCategory(str, enum.Enum):
    HOUSING = "Housing"
    FOOD = "Food"
    HEALTH = "Health"
    TRANSPORTATION = "Transportation"


class Expense(TimestampMixin, Base):
    __tablename__ = "expense"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    amount: Mapped[int] = mapped_column(Integer)
    category: Mapped[ExpenseCategory] = mapped_column()
    expense_note: Mapped[Text | None] = mapped_column()
    

    # Foreign Key
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
