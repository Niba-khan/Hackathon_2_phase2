from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
import uuid
from datetime import datetime

if TYPE_CHECKING:
    from .user_optimized import User

class JWTTokenBase(SQLModel):
    token_hash: str = Field(unique=True, index=True)
    user_id: uuid.UUID = Field(foreign_key="users.id")
    expires_at: datetime
    is_revoked: bool = Field(default=False)
    token_type: str = Field(default="access")  # access or refresh

class JWTToken(JWTTokenBase, table=True):
    __tablename__ = "jwt_tokens"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to User
    user: "User" = Relationship(back_populates="tokens")

class JWTTokenRead(JWTTokenBase):
    id: uuid.UUID
    created_at: datetime

class JWTTokenCreate(JWTTokenBase):
    pass

class JWTTokenUpdate(SQLModel):
    is_revoked: Optional[bool] = None