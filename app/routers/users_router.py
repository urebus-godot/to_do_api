from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas import UserResponse, UserRequest
from app.models import User
from app.service import users_service
from app.dependency import get_db, get_current_user

router = APIRouter()


@router.get("/users/me", response_model=UserResponse)
def get_user(current_user: User = Depends(get_current_user)) -> UserResponse:
    return UserResponse.model_validate(current_user)

@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: UserRequest, db: Session = Depends(get_db)) -> UserResponse:
    return users_service.create_user(db, user)