from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from app.models.task import TaskStatus

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = None
    status: Optional[TaskStatus] = None

class TaskOut(BaseModel):
    id: UUID
    title: str
    description: Optional[str] = None
    status: TaskStatus

    model_config = {"from_attributes": True}
 