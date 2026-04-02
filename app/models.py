from datetime import datetime

from sqlalchemy import column, DECIMAL, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base

class Task(Base):
    __tablename__ = "task"
    task_id: Mapped[int] = mapped_column(primary_key=True)
    author: Mapped[str] = mapped_column()
    task_name: Mapped[str] = mapped_column()
    description: Mapped[str]  = mapped_column()
    deadline: Mapped[datetime] = mapped_column()
    is_completed: Mapped[bool] = mapped_column()
