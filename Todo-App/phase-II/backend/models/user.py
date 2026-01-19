from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional, List
import uuid

class UserBase(SQLModel):
    email: str = Field(unique=True, nullable=False, max_length=255)

class User(UserBase, table=True):
    """
    User model representing an authenticated user in the system.
    """
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    hashed_password: str = Field(nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    # Relationship with Tasks
    tasks: List["Task"] = Field(default=[], sa_relationship_kwargs={"back_populates": "user"})

    # Update updated_at field before each update
    def __setattr__(self, name, value):
        if name == 'updated_at':
            super().__setattr__(name, datetime.utcnow())
        elif name != 'updated_at':
            super().__setattr__(name, value)
            if hasattr(self, 'updated_at'):
                super().__setattr__('updated_at', datetime.utcnow())

class UserRead(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime

class UserCreate(UserBase):
    password: str

class UserUpdate(SQLModel):
    email: Optional[str] = None