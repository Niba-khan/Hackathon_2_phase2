from sqlmodel import SQLModel, Field
from typing import Optional
import uuid
from datetime import datetime, timedelta

class AuthenticationSessionBase(SQLModel):
    user_id: uuid.UUID = Field(foreign_key="users.id")
    jwt_token_hash: str = Field(foreign_key="jwt_tokens.token_hash")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_accessed_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime = Field(default_factory=lambda: datetime.utcnow() + timedelta(hours=24))

class AuthenticationSession(AuthenticationSessionBase, table=True):
    __tablename__ = "authentication_sessions"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    is_active: bool = Field(default=True)
    ip_address: Optional[str] = Field(default=None)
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