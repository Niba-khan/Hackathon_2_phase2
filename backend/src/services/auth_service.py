from sqlmodel import Session, select
import bcrypt
from datetime import datetime, timedelta
from jose import JWTError, jwt
from typing import Optional
from fastapi import HTTPException, status

# Using absolute imports for optimized models
from src.models.user_optimized import User, UserCreate
from src.models.jwt_token_optimized import JWTToken
from src.models.auth_session_optimized import AuthenticationSession
import uuid

import os
import secrets
from config import settings

# JWT settings - these come from configuration
SECRET_KEY = settings.SECRET_KEY
if not SECRET_KEY:
    print("Warning: SECRET_KEY not set in environment. Using a random secret for development.")
    SECRET_KEY = secrets.token_urlsafe(32)  # Generate a random secret for development

ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES


class AuthService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a plain password against a hashed password."""
        password_bytes = plain_password.encode('utf-8')
        hashed_bytes = hashed_password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_bytes)

    def get_password_hash(self, password: str) -> str:
        """Generate a hash for a plain password."""
        # Bcrypt has a 72 character limit, so we truncate if necessary
        if len(password) > 72:
            password = password[:72]
        password_bytes = password.encode('utf-8')
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode('utf-8')

    def create_user(self, user_create: UserCreate) -> User:
        """Create a new user with a hashed password."""
        try:
            # Check if user with this email already exists
            existing_user = self.db_session.exec(
                select(User).where(User.email == user_create.email)
            ).first()

            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Email already registered"
                )

            # Create new user with hashed password
            hashed_password = self.get_password_hash(user_create.password)
            user = User(
                email=user_create.email,
                hashed_password=hashed_password,
                is_active=True,
                email_verified=False
            )

            self.db_session.add(user)
            self.db_session.commit()
            self.db_session.refresh(user)

            return user
        except HTTPException:
            # Re-raise HTTP exceptions
            raise
        except Exception as e:
            self.db_session.rollback()
            raise e

    def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate a user by email and password."""
        user = self.db_session.exec(
            select(User).where(User.email == email)
        ).first()
        
        if not user or not self.verify_password(password, user.hashed_password):
            return None
        
        return user

    def create_access_token(self, user_id: str) -> str:
        """Create a new access token for a user."""
        from utils.jwt_utils import create_access_token

        data = {"sub": str(user_id)}
        expire_delta = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        return create_access_token(data, expires_delta=expire_delta)

    def decode_access_token(self, token: str) -> Optional[str]:
        """Decode an access token and return the user ID."""
        from utils.jwt_utils import get_user_id_from_token
        return get_user_id_from_token(token)

    def create_jwt_token_record(self, token: str, user_id: str) -> JWTToken:
        """Create a record of the JWT token in the database."""
        token_hash = self.get_password_hash(token)
        expire_time = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
        jwt_token = JWTToken(
            token_hash=token_hash,
            user_id=user_id,
            expires_at=expire_time
        )
        
        self.db_session.add(jwt_token)
        self.db_session.commit()
        self.db_session.refresh(jwt_token)
        
        return jwt_token

    def create_auth_session(self, user_id: str, token: str, ip_address: Optional[str] = None, user_agent: Optional[str] = None) -> AuthenticationSession:
        """Create an authentication session record."""
        token_hash = self.get_password_hash(token)
        
        auth_session = AuthenticationSession(
            user_id=user_id,
            jwt_token_hash=token_hash,
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        self.db_session.add(auth_session)
        self.db_session.commit()
        self.db_session.refresh(auth_session)
        
        return auth_session

    def invalidate_token(self, token: str) -> bool:
        """Mark a JWT token as revoked in the database."""
        token_hash = self.get_password_hash(token)
        
        jwt_token = self.db_session.exec(
            select(JWTToken).where(JWTToken.token_hash == token_hash)
        ).first()
        
        if jwt_token:
            jwt_token.is_revoked = True
            self.db_session.add(jwt_token)
            self.db_session.commit()
            return True

        return False


from fastapi import Request, HTTPException, status
from src.database import get_session
from src.utils.jwt_utils import get_user_id_from_token
from src.models.user_optimized import User
from sqlmodel import select
from contextlib import contextmanager

async def validate_user_session(request: Request):
    """
    Validate the user session from the request.
    This function can be used as a FastAPI dependency.
    """
    from fastapi import HTTPException, status
    from ..database import get_session
    from ..utils.jwt_utils import get_user_id_from_token
    from ..models.user_optimized import User
    from sqlmodel import select
    from contextlib import contextmanager

    @contextmanager
    def get_db_session():
        """Context manager for database sessions."""
        db_gen = get_session()
        db = next(db_gen)
        try:
            yield db
        finally:
            db.close()

    # Get token from authorization header
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = auth_header[len("Bearer "):]

    # Verify the token
    user_id = get_user_id_from_token(token)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Get user from database using proper context management
    with get_db_session() as db:
        user = db.exec(select(User).where(User.id == user_id)).first()
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Inactive user",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return user