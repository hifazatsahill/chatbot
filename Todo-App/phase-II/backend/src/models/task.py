from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional
import uuid
from pydantic import field_validator


class TaskBase(SQLModel):
    title: str
    description: Optional[str] = None
    completed: bool = False
    user_id: str = Field(index=True)

    @field_validator('title')
    def validate_title(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Title cannot be empty')
        if len(v) > 255:
            raise ValueError('Title must be less than 255 characters')
        return v.strip()


class Task(TaskBase, table=True):
    """
    Task model representing a todo item owned by a specific user.
    """
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    description: Optional[str] = None
    completed: bool = False
    user_id: str = Field(index=True, foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to User
    user: Optional["User"] = Relationship(
        sa_relationship_kwargs={
            "primaryjoin": "Task.user_id == User.id",
            "back_populates": "tasks"
        }
    )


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


# Import at the bottom to avoid circular imports
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .user import User