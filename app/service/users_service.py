from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repository import users_repository
from app.schemas import UserResponse, UserRequest

def create_user(db: Session, user: UserRequest) -> UserResponse:
    if users_repository.get_user(db, user.username):
        raise HTTPException(status_code=400, detail=f"User with username {user.username} already exists in the database!")

    user = users_repository.create_user(db, user.username, user.description)
    db.commit()

    return UserResponse.model_validate(user)