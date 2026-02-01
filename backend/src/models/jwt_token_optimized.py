from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
import uuid
from datetime import datetime
from sqlalchemy import Index

if TYPE_CHECKING:
    from .user_optimized import User

class JWTTokenBase(SQLModel):
    token_hash: str = Field(unique=True, index=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", index=True)  # Added index for JOINs
    expires_at: datetime = Field(index=True)  # Added index for cleanup operations
    is_revoked: bool = Field(default=False, index=True)  # Added index for validation
    token_type: str = Field(default="access", index=True)  # Added index for filtering by type


class JWTToken(JWTTokenBase, table=True):
    __tablename__ = "jwt_tokens"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for time-based queries

    # Relationship to User
    user: "User" = Relationship(sa_relationship_kwargs={"lazy": "selectin"})


class JWTTokenRead(JWTTokenBase):
    id: uuid.UUID
    created_at: datetime


class JWTTokenCreate(JWTTokenBase):
    pass


class JWTTokenUpdate(SQLModel):
    is_revoked: Optional[bool] = None


# Define composite indexes for the jwt_tokens table
Index("idx_jwt_tokens_user_revoked", JWTToken.user_id, JWTToken.is_revoked)
Index("idx_jwt_tokens_expires_revoked", JWTToken.expires_at, JWTToken.is_revoked)