from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repository import to_do as to_do_repository
from app.models import Task, User
from app.schemas import TaskRequest, TaskResponse

def get_task_by_name(db: Session, task_name: str, current_user: User) -> Task:
    if not to_do_repository.is_task_exists(db, task_name, current_user.user_id):
        raise HTTPException(404, detail=f"Task with name {task_name} doesn't exist in the the database")
    
    task = to_do_repository.get_task_by_name(db, task_name, current_user.user_id)
    return TaskResponse.model_validate(task)

def get_task_by_id(db: Session, task_id: int, current_user: User) -> Task:
    if not to_do_repository.is_task_exists_by_id(db, task_id, current_user.user_id):
        raise HTTPException(
            404, 
            detail=f"Task with id {task_id} doesn't exist in the the database"
            )
    
    task = to_do_repository.get_task_by_id(db, task_id, current_user.user_id)
    return TaskResponse.model_validate(task)

def get_all_tasks(db: Session, current_user: User) -> list[Task]:
    tasks = to_do_repository.get_all_tasks(db, current_user.user_id)
    
    if not tasks:
        raise HTTPException(400, detail="There isn't any tasks in the database!")
    return tasks

def create_task(db: Session, task: TaskRequest, current_user: User) -> TaskResponse:
    if to_do_repository.is_task_exists(db, task.task_name, current_user.user_id):
        raise HTTPException(
            400, 
            detail=f"Task with name {task.task_name} already exists in the database!"
            )
    task = to_do_repository.create_task(
        db, task.task_name, task.description, task.deadline, datetime.now(), current_user.user_id
        )
    db.commit()

    return TaskResponse.model_validate(task)

def mark_task_as_completed(db: Session, task_name: str, current_user: User):
    if not to_do_repository.is_task_exists(db, task_name, current_user.user_id):
        raise HTTPException(
            404, 
            detail=f"Task with name {task_name} doesn't exist in the database!"
            )
    
    if to_do_repository.is_task_completed(db, task_name, current_user.user_id):
        raise HTTPException(
            400, 
            detail=f"Task with name {task_name} was already marked as completed!"
            )
    
    to_do_repository.mark_task_as_completed(db, task_name, current_user.user_id)
    db.commit()
    return {"Message": f"Task with name {task_name} has been marked as completed!"}

def delete_task(db: Session, task_name: str, current_user: User):
    if not to_do_repository.is_task_exists(db, task_name, current_user.user_id):
        raise HTTPException(
            404, 
            detail=f"Task with name {task_name} doesn't exist in the database!"
            )
    
    to_do_repository.delete_task(db, task_name, current_user.user_id)
    db.commit()

    return {"Message": f"Task with name {task_name} has been deleted"}

def delete_all_tasks(db: Session, current_user: User):
    if get_all_tasks(db, current_user.user_id):
        to_do_repository.delete_all_tasks(db, current_user.user_id)
    else:
        raise HTTPException(
            400,
            detail="There isn't any tasks in the database!"
        )
    return {"Message": "All tasks has been deleted"}