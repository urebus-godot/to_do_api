from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repository import to_do as to_do_repository
from app.models import Task
from app.schemas import TaskRequest, TaskResponse

def get_task_by_name(db: Session, task_name: str) -> Task:
    if not to_do_repository.is_task_exists(db, task_name):
        raise HTTPException(404, detail=f"Task with name {task_name} doesn't exist in the the database")
    
    task = to_do_repository.get_task_by_name(db, task_name)
    return TaskResponse.model_validate(task)

def get_task_by_id(db: Session, task_id: int) -> Task:
    if not to_do_repository.is_task_exists_by_id(db, task_id):
        raise HTTPException(
            404, 
            detail=f"Task with id {task_id} doesn't exist in the the database"
            )
    
    task = to_do_repository.get_task_by_id(db, task_id)
    return TaskResponse.model_validate(task)

def get_all_tasks(db: Session) -> list[Task]:
    return to_do_repository.get_all_tasks(db)

def create_task(db: Session, task: TaskRequest) -> TaskResponse:
    if to_do_repository.is_task_exists(db, task.task_name):
        raise HTTPException(
            400, 
            detail=f"Task with name {task.task_name} already exists in the database!"
            )
    task = to_do_repository.create_task(
        db, task.task_name, task.author, task.description, task.deadline, datetime.now()
        )
    db.commit()

    return TaskResponse.model_validate(task)

def mark_task_as_completed(db: Session, task_name: str):
    if not to_do_repository.is_task_exists(db, task_name):
        raise HTTPException(
            404, 
            detail=f"Task with name {task_name} doesn't exist in the database!"
            )
    
    if to_do_repository.is_task_completed(db, task_name):
        raise HTTPException(
            400, 
            detail=f"Task with name {task_name} was already marked as completed!"
            )
    
    to_do_repository.mark_task_as_completed(db, task_name)
    db.commit()
    return {"Message": f"Task with name {task_name} has been marked as completed!"}

def delete_task(db: Session, task_name: str):
    if not to_do_repository.is_task_exists(db, task_name):
        raise HTTPException(
            404, 
            detail=f"Task with name {task_name} doesn't exist in the database!"
            )
    
    to_do_repository.delete_task(db, task_name)
    db.commit()

def delete_all_tasks(db: Session):
    if get_all_tasks(db):
        to_do_repository.delete_all_tasks(db)
    else:
        raise HTTPException(
            400,
            detail="There isn't any tasks in the database!"
        )