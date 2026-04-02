from datetime import datetime

from sqlalchemy import column, DECIMAL, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base

class Task(Base):
    __tablename__ = "task"
    task_id: Mapped[int] = mapped_column(primary_key=True)
    author: Mapped[str] = mapped_column()
    task_name: Mapped[str] = mapped_column()
    description: Mapped[str]  = mapped_column(default=None)
    deadline: Mapped[datetime] = mapped_column()
    creation_date: Mapped[datetime] = mapped_column()
    is_completed: Mapped[bool] = mapped_column(default=False)

class User(Base):
    __tablename__ = "user"
    user_id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] = mapped_column()
