from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

class TaskRequest(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    task_name: str = Field(
        ..., min_length=1, max_length=40, 
        json_schema_extra={"strip_whitespace": True}
        )
    description: str  = Field(..., max_length=500)
    deadline: datetime

class TaskResponse(TaskRequest):
    model_config = ConfigDict(from_attributes=True)
    creation_date: datetime
    task_id: int
    is_completed: bool


class UserRequest(BaseModel):
    username: str = Field(..., max_length=64)
    description: str | None = Field(..., max_length=300)

class UserResponse(UserRequest):
    model_config = ConfigDict(from_attributes=True)
    user_id: int