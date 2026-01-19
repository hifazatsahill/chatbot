from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional
import uuid
from .user import User

class TaskBase(SQLModel):
    title: str = Field(nullable=False, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)
    user_id: str = Field(foreign_key="user.id", nullable=False)

class Task(TaskBase, table=True):
    """
    Task model representing a personal todo item with association to a specific user.
    """
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    # Relationship with User
    user: Optional[User] = Relationship(back_populates="tasks")

    # Update updated_at field before each update
    def __setattr__(self, name, value):
        if name == 'updated_at':
            super().__setattr__(name, datetime.utcnow())
        elif name != 'updated_at':
            super().__setattr__(name, value)
            if hasattr(self, 'updated_at'):
                super().__setattr__('updated_at', datetime.utcnow())

class TaskRead(TaskBase):
    id: str
    created_at: datetime
    updated_at: datetime

class TaskCreate(TaskBase):
    pass

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class TaskPartialUpdate(SQLModel):
    completed: Optional[bool] = None