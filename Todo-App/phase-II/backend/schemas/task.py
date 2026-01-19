from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel

class TaskBase(SQLModel):
    title: str
    description: Optional[str] = None
    completed: bool = False
    user_id: str

class TaskRead(TaskBase):
    id: str
    created_at: datetime
    updated_at: datetime

class TaskCreate(TaskBase):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class TaskPartialUpdate(SQLModel):
    completed: Optional[bool] = None

class TaskFilter(BaseModel):
    completed: Optional[bool] = None