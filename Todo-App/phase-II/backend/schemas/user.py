from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel

class UserBase(SQLModel):
    email: str

class UserRead(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime

class UserCreate(UserBase):
    password: str

class UserUpdate(SQLModel):
    email: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: str
    email: str