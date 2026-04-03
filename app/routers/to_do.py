from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.service import to_do as to_do_service
from app.dependency import get_db
from app.schemas import TaskRequest, TaskResponse

router = APIRouter()

@router.get("/tasks", response_model=list[TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    return to_do_service.get_all_tasks(db)

@router.get("/tasks/{task_name}")
def get_task_by_name(task_name: str, db: Session = Depends(get_db)):
    return to_do_service.get_task_by_name(db, task_name)

@router.get("/tasks/{task_id}/")
def get_task_by_id(task_id: int, db: Session = Depends(get_db)):
    return to_do_service.get_task_by_id(db, task_id)

@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskRequest, db: Session = Depends(get_db)):
    return to_do_service.create_task(db, task)

@router.put("/tasks/{task_name}")
def mark_task_as_completed(task_name: str, db: Session = Depends(get_db)):
    return to_do_service.mark_task_as_completed(db, task_name)

@router.delete("/tasks/{task_name}")
def delete_task(task_name: str, db: Session = Depends(get_db)):
    to_do_service.delete_task(db, task_name)
    return {"Message": f"Task with name {task_name} has been deleted"}

@router.delete("/tasks")
def delete_all_tasks(db: Session = Depends(get_db)):
    to_do_service.delete_all_tasks(db)
    return {"Message": "All tasks has been deleted"}