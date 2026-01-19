from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Dict
from ..config import settings
from ..models.user import User
from ..services.auth import get_user_by_email
from sqlmodel import Session
from ..core.database import get_session


security = HTTPBearer()


def verify_token(token: str) -> Dict:
    """Verify JWT token and return payload"""
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Could not validate credentials")
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
) -> User:
    """Get current user from JWT token"""
    token = credentials.credentials
    payload = verify_token(token)
    email = payload.get("sub")

    if email is None:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

    user = get_user_by_email(session, email=email)
    if user is None:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

    return user


def verify_user_id_match(token_user_id: str, path_user_id: str) -> bool:
    """Verify that the user_id in the token matches the user_id in the path"""
    return token_user_id == path_user_id


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    """Extract user ID from JWT token"""
    token = credentials.credentials
    payload = verify_token(token)
    user_id = payload.get("user_id")
    email = payload.get("sub")  # Using email as identifier if user_id not in token

    if user_id:
        return user_id
    elif email:
        # In our implementation, we use email as the primary identifier
        # You could modify this to include user_id in the token payload
        # For now, returning email as the identifier
        return email
    else:
        raise HTTPException(status_code=401, detail="Could not validate credentials")