from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING, List
import uuid
from datetime import datetime
from sqlalchemy import Index

if TYPE_CHECKING:
    from .todo_task_optimized import TodoTask

class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    is_active: bool = Field(default=True, index=True)  # Added index for filtering active users
    email_verified: bool = Field(default=False, index=True)  # Added index for verification status

class User(UserBase, table=True):
    __tablename__ = "users"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for time-based queries
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships to TodoTask and JWTToken
    todos: List["TodoTask"] = Relationship(back_populates="user", sa_relationship_kwargs={"lazy": "selectin"})
    # Note: tokens relationship would be added here if needed

class UserRead(UserBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

class UserCreate(UserBase):
    password: str

class UserUpdate(SQLModel):
    email: Optional[str] = None
    is_active: Optional[bool] = None
    email_verified: Optional[bool] = None
    password: Optional[str] = None


# Define composite indexes for the users table
Index("idx_users_created_at_active", User.created_at, User.is_active)