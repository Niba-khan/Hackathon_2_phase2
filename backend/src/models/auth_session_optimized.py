from sqlmodel import SQLModel, Field
from typing import Optional
import uuid
from datetime import datetime, timedelta
from sqlalchemy import Index

class AuthenticationSessionBase(SQLModel):
    user_id: uuid.UUID = Field(foreign_key="users.id", index=True)  # Added index for JOINs
    jwt_token_hash: str = Field(index=True)  # Added index for token lookup
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for time-based queries
    last_accessed_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for access tracking
    expires_at: datetime = Field(default_factory=lambda: datetime.utcnow() + timedelta(hours=24), index=True)  # Added index for cleanup


class AuthenticationSession(AuthenticationSessionBase, table=True):
    __tablename__ = "authentication_sessions"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    is_active: bool = Field(default=True, index=True)  # Added index for active session checks
    ip_address: Optional[str] = Field(default=None, index=True)  # Added index for IP-based queries
    user_agent: Optional[str] = Field(default=None)


class AuthenticationSessionRead(AuthenticationSessionBase):
    id: uuid.UUID
    is_active: bool
    ip_address: Optional[str]
    user_agent: Optional[str]


class AuthenticationSessionCreate(AuthenticationSessionBase):
    pass


class AuthenticationSessionUpdate(SQLModel):
    is_active: Optional[bool] = None
    last_accessed_at: Optional[datetime] = None


# Define composite indexes for the authentication_sessions table
Index("idx_auth_sessions_user_active", AuthenticationSession.user_id, AuthenticationSession.is_active)
Index("idx_auth_sessions_token_active", AuthenticationSession.jwt_token_hash, AuthenticationSession.is_active)
Index("idx_auth_sessions_expires_active", AuthenticationSession.expires_at, AuthenticationSession.is_active)