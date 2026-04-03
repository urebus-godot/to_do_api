from collections.abc import Generator

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.db import Session as LocalSession
from app.repository import users_repository
from app.models import User

security = HTTPBearer()

def get_db() -> Generator[Session, None, None]:
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()

def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security), 
        db: Session = Depends(get_db)
        ) -> User:
    username = credentials.credentials
    user = users_repository.get_user(db, username)

    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    return user