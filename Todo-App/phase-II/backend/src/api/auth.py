from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..models.user import UserCreate, UserRead
from ..services.auth import create_user, get_user_by_email
from ..core.database import get_session
from ..auth.jwt_handler import create_access_token
from ..auth.middleware import get_current_user
from datetime import timedelta
from ..config import settings

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=UserRead)
def register_user(user_create: UserCreate, session: Session = Depends(get_session)):
    """Register a new user"""
    # Check if user already exists
    existing_user = get_user_by_email(session, user_create.email)
    if existing_user:
        raise HTTPException(status_code=409, detail="User already exists")

    # Create new user
    db_user = create_user(session, user_create)

    return db_user


@router.post("/login")
def login_user(user_credentials: UserCreate, session: Session = Depends(get_session)):
    """Authenticate user and return JWT token"""
    user = authenticate_user(session, user_credentials.email, user_credentials.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    # Create access token
    access_token_expires = timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "created_at": user.created_at,
            "updated_at": user.updated_at
        }
    }


@router.get("/me", response_model=UserRead)
def get_current_user_profile(current_user = Depends(get_current_user)):
    """Get current user's profile information"""
    return current_user
