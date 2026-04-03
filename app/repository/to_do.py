from datetime import datetime

from sqlalchemy.orm import Session

from app.models import Task

def is_task_exists(db: Session, task_name: str, user_id: int) -> bool:
    return db.query(Task).filter(Task.task_name == task_name, Task.user_id == user_id).first() is not None

def is_task_exists_by_id(db: Session, task_id: int, user_id: int) -> bool:
    return db.query(Task).filter(Task.task_id == task_id, Task.user_id == user_id).first() is not None

def is_task_completed(db: Session, task_name: str, user_id: int) -> bool:
    task = get_task_by_name(db, task_name, user_id)
    return task.is_completed

def get_task_by_name(db: Session, task_name: str, user_id: int) -> Task:
    return db.query(Task).filter(Task.task_name == task_name, Task.user_id == user_id).first()

def get_task_by_id(db: Session, task_id: int, user_id: int) -> Task:
    return db.query(Task).filter(Task.task_id == task_id, Task.user_id == user_id).first()

def get_all_tasks(db: Session, user_id: int) -> list[Task]:
    return db.query(Task).filter(Task.user_id == user_id).all()

def create_task(
        db: Session, task_name: str, description: str, 
        deadline: datetime, creation_date: datetime, user_id: int
          ) -> Task:
    task = Task(
        task_name=task_name, description=description,
        deadline=deadline, creation_date=creation_date,
        user_id=user_id
        )
    db.add(task)
    db.flush()
    return task

def mark_task_as_completed(db: Session, task_name: str, user_id: int) -> None:
    task = get_task_by_name(db, task_name, user_id)
    task.is_completed = True

def delete_task(db: Session, task_name: str, user_id: int) -> None:
    task = get_task_by_name(db, task_name, user_id)
    db.delete(task)
    db.flush()

def delete_all_tasks(db: Session, user_id: int) -> None:
    tasks = db.query(Task).filter(Task.user_id == user_id)
    db.delete(tasks)
    db.flush()