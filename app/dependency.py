from typing import Generator

from sqlalchemy.orm import Session

from app.db import Session as LocalSession

def get_db() -> Generator[Session, None, None]:
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()
