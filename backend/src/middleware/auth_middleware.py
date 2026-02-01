from fastapi import HTTPException, status, Request, Depends
from fastapi.security.http import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError
from typing import Optional
import logging
from utils.jwt_utils import verify_token, get_user_id_from_token
from models.user_optimized import User
from database import get_session
from sqlmodel import select
from contextlib import contextmanager

# Set up logger
logger = logging.getLogger(__name__)

security = HTTPBearer()


@contextmanager
def get_db_session():
    """Context manager for database sessions."""
    db_gen = get_session()
    db = next(db_gen)
    try:
        yield db
    finally:
        db.close()


async def get_current_user(request: Request) -> User:
    """
    Dependency to get the current user from the JWT token in the request.
    """
    credentials: Optional[HTTPAuthorizationCredentials] = await security.__call__(request)

    if not credentials or not credentials.credentials:
        logger.warning("No credentials provided in request")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = credentials.credentials

    # Verify the token
    payload = verify_token(token)
    if payload is None:
        logger.warning("Invalid token provided")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Check if token is expired
    user_id = get_user_id_from_token(token)
    if user_id is None:
        logger.warning("Token is expired or invalid")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token is expired or invalid",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Get user from database using proper context management
    with get_db_session() as db:
        user = db.exec(select(User).where(User.id == user_id)).first()
        if user is None:
            logger.warning(f"User not found for ID: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if not user.is_active:
            logger.warning(f"Inactive user attempted access: {user_id}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Inactive user",
                headers={"WWW-Authenticate": "Bearer"},
            )

    logger.info(f"Successfully authenticated user: {user_id}")
    return user