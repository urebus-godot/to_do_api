from typing import Generator

from sqlalchemy.orm import Session

from app.db import Session

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
