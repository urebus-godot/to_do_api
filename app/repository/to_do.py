from datetime import datetime

from sqlalchemy.orm import Session

from app.models import Task

def is_task_exists(db: Session, task_name: str) -> bool:
    return db.query(Task).filter(Task.task_name == task_name).first() is not None

def is_task_exists_by_id(db: Session, task_id: int) -> bool:
    return db.query(Task).filter(Task.task_id == task_id).first() is not None

def is_task_completed(db: Session, task_name: str) -> bool:
    task = get_task_by_name(db, task_name)
    return task.is_completed

def get_task_by_name(db: Session, task_name: str) -> Task:
    return db.query(Task).filter(Task.task_name == task_name).first()

def get_task_by_id(db: Session, task_id: int) -> Task:
    return db.query(Task).filter(Task.task_id == task_id).first()

def get_all_tasks(db: Session) -> list[Task]:
    return db.query(Task).all()

def create_task(
        db: Session, task_name: str,
        author: str, description: str, 
        deadline: datetime, creation_date: datetime 
          ) -> Task:
    task = Task(
        task_name=task_name, author=author, description=description,
        deadline=deadline, creation_date=creation_date
        )
    db.add(task)
    db.flush()
    return task

def mark_task_as_completed(db: Session, task_name: str) -> None:
    task = get_task_by_name(db, task_name)
    task.is_completed = True

def delete_task(db: Session, task_name: str) -> None:
    task = get_task_by_name(db, task_name)
    db.delete(task)
    db.flush()

def delete_all_tasks(db: Session) -> None:
    db.query(Task).delete()