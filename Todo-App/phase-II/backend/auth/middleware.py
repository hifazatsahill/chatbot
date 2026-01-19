from fastapi import HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError
from ..auth.utils import verify_token
from ..schemas.user import TokenData

security = HTTPBearer()

def verify_jwt_token(credentials: HTTPAuthorizationCredentials = security) -> TokenData:
    """
    Verify JWT token from Authorization header and return token data
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    token = credentials.credentials
    try:
        token_data = verify_token(token)
        if token_data is None:
            raise credentials_exception
        return token_data
    except JWTError:
        raise credentials_exception

def validate_user_id_match(url_user_id: str, token_user_id: str) -> bool:
    """
    Validate that the user_id in the URL matches the user_id in the JWT token
    """
    if url_user_id != token_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: User ID mismatch"
        )
    return True