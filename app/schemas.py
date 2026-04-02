from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class CreateTaskRequest(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    author: str = Field(..., max_length=40)
    task_name: str = Field(..., min_length=1, max_length=40)
    description: str  = Field('', max_length=40)
    deadline: datetime


class TaskResponse(CreateTaskRequest):
    model_config = ConfigDict(from_attributes=True)
    task_id: int
    
