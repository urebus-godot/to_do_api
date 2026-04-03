from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.service import to_do as to_do_service
from app.dependency import get_db, get_current_user
from app.schemas import TaskRequest, TaskResponse
from app.models import User

router = APIRouter()

@router.get("/tasks", response_model=list[TaskResponse])
def get_all_tasks(
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ) -> list[TaskResponse]:
    return to_do_service.get_all_tasks(db, current_user)

@router.get("/tasks/{task_name}", response_model=TaskResponse)
def get_task_by_name(
    task_name: str, db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ) -> TaskResponse:
    return to_do_service.get_task_by_name(db, task_name, current_user)

@router.get("/tasks/{task_id}/", response_model=TaskResponse)
def get_task_by_id(
    task_id: int, db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ) -> TaskResponse:
    return to_do_service.get_task_by_id(db, task_id, current_user)

@router.post("/tasks", response_model=TaskResponse, 
             status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskRequest, db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ) -> TaskResponse:
    return to_do_service.create_task(db, task, current_user)

@router.put("/tasks/{task_name}")
def mark_task_as_completed(
    task_name: str, db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ) -> dict[str, str]:
    return to_do_service.mark_task_as_completed(db, task_name, current_user)

@router.delete("/tasks/{task_name}")
def delete_task(
    task_name: str, db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ) -> dict[str, str]:
    return to_do_service.delete_task(db, task_name, current_user)

@router.delete("/tasks")
def delete_all_tasks(
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ) -> dict[str, str]:
    return to_do_service.delete_all_tasks(db, current_user)