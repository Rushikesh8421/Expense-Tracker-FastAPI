from database import SessionLocal
from collections.abc import Generator
from sqlalchemy.orm import Session

def get_db() -> Generator[Session]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()