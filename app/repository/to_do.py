from datetime import datetime

from sqlalchemy.orm import Session

from app.models import Task

def is_task_exists(db: Session, task_name: str) -> bool:
    return db.query(Task).filter(Task.task_name == task_name).first() is not None

def is_task_exists_by_id(db: Session, task_id: int) -> bool:
    return db.query(Task).filter(Task.task_id == task_id).first() is not None

def get_task_by_name(db: Session, task_name: str) -> Task:
    return db.query(Task).filter(Task.name == task_name).first()

def get_task_by_id(db: Session, task_id: int) -> Task:
    return db.query(Task).filter(Task.task_id == task_id).first()

def get_all_tasks(db: Session) -> list[Task]:
    return db.query(Task).all()

def create_task(
        db: Session, task_name: str,
        author: str, description: str, 
        deadline: datetime, 
          ) -> Task:
    task = Task(
        task_name=task_name, author=author, description=description,
        deadline=deadline, creation_date=datetime.now()
        )
    db.add(task)
    db.flush()
    return task

def mark_task_as_completed(db: Session, task_name: str):
    task = get_task_by_name(db, task_name)
    task.is_completed = True

def delete_task(db: Session, task_name: str):
    task = get_task_by_name(db, task_name)
    db.delete(task)