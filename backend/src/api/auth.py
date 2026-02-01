from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session
from typing import Optional
import logging

# Using absolute imports to avoid module issues
from models.user_optimized import User, UserCreate, UserRead
from services.auth_service import AuthService
from database import get_session
from utils.jwt_utils import create_access_token
from utils.input_validation import sanitize_input, validate_email_format, validate_password_strength

# Set up logger
logger = logging.getLogger(__name__)

router = APIRouter(tags=["auth"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(
    user_create: UserCreate,
    request: Request,
    db: Session = Depends(get_session)
):
    """
    Register a new user account.
    """
    # Sanitize and validate input
    email = sanitize_input(user_create.email)
    password = user_create.password  # Don't sanitize password as it might contain special chars needed

    # Validate email format
    if not validate_email_format(email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )

    # Validate password strength
    if not validate_password_strength(password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be at least 8 characters long and contain uppercase, lowercase, and digit"
        )

    logger.info(f"Registration attempt for email: {email}")

    try:
        auth_service = AuthService(db_session=db)
        user = auth_service.create_user(user_create)

        logger.info(f"Successfully created user with ID: {user.id}")
        return user
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error registering user {email}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Registration failed"
        )


@router.post("/login")
async def login(
    request: Request,
    email: str,
    password: str,
    db: Session = Depends(get_session)
):
    """
    Authenticate user and return JWT token.
    """
    # Sanitize email input
    email = sanitize_input(email)

    # Validate email format
    if not email or not validate_email_format(email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )

    logger.info(f"Login attempt for email: {email}")

    try:
        auth_service = AuthService(db_session=db)
        user = auth_service.authenticate_user(email, password)

        if not user:
            logger.warning(f"Failed login attempt for email: {email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if not user.is_active:
            logger.warning(f"Inactive user attempted login: {user.id}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Inactive user",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create access token
        access_token = auth_service.create_access_token(str(user.id))

        # Create JWT token record in DB
        auth_service.create_jwt_token_record(access_token, str(user.id))

        # Create auth session record
        auth_service.create_auth_session(
            user_id=str(user.id),
            token=access_token,
            ip_address=request.client.host,
            user_agent=request.headers.get("user-agent")
        )

        logger.info(f"Successfully logged in user: {user.id}")

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user_id": user.id,
            "email": user.email
        }
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error during login for email {email}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Login failed"
        )


@router.post("/logout")
async def logout(
    request: Request,
    db: Session = Depends(get_session)
):
    """
    Invalidate the current user session.
    """
    # Get token from authorization header
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = auth_header[len("Bearer "):]

    logger.info("Logout request received")

    try:
        auth_service = AuthService(db_session=db)
        success = auth_service.invalidate_token(token)

        if success:
            logger.info("Successfully logged out user")
            return {"message": "Successfully logged out"}
        else:
            logger.warning("Attempted to logout with invalid token")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid token"
            )
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error during logout: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Logout failed"
        )