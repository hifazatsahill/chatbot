from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import Optional
from datetime import timedelta
from ..database.session import get_session
from ..models.user import User, UserCreate
from ..schemas.user import UserRead, UserLogin, Token
from ..auth.utils import verify_password, get_password_hash, create_access_token
from ..utils.exceptions import InvalidCredentialsException, DuplicateEmailException

router = APIRouter()

@router.post("/auth/register", response_model=UserRead)
def register(user: UserCreate, session: Session = Depends(get_session)):
    """
    Register a new user
    """
    # Check if user with email already exists
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise DuplicateEmailException(user.email)

    # Hash the password
    hashed_password = get_password_hash(user.password)

    # Create new user
    db_user = User(
        email=user.email,
        hashed_password=hashed_password
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user

@router.post("/auth/login", response_model=Token)
def login(user_credentials: UserLogin, session: Session = Depends(get_session)):
    """
    Authenticate user and return access token
    """
    # Find user by email
    user = session.exec(select(User).where(User.email == user_credentials.email)).first()

    if not user or not verify_password(user_credentials.password, user.hashed_password):
        raise InvalidCredentialsException()

    # Create access token
    access_token_expires = timedelta(minutes=30)  # 30 minutes expiration
    access_token = create_access_token(
        data={"sub": user.id, "email": user.email},
        expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/auth/logout")
def logout():
    """
    Logout user (client-side token removal is sufficient)
    """
    return {"message": "Logged out successfully"}