from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING, List
import uuid
from datetime import datetime
from sqlalchemy import Index

if TYPE_CHECKING:
    from .user_optimized import User

class UserTaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=255, index=True)  # Added index for search/filtering
    description: Optional[str] = Field(default=None)
    is_completed: bool = Field(default=False, index=True)  # Added index for filtering


class UserTask(UserTaskBase, table=True):
    __tablename__ = "user_tasks"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for sorting/time-based queries
    updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for update tracking
    owner_user_id: uuid.UUID = Field(foreign_key="users.id", index=True)  # Added index for JOINs and filtering

    # Relationship to User
    owner: "User" = Relationship(sa_relationship_kwargs={"lazy": "selectin"})


class UserTaskRead(UserTaskBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    owner_user_id: uuid.UUID


class UserTaskCreate(UserTaskBase):
    pass


class UserTaskUpdate(SQLModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None)
    is_completed: Optional[bool] = None


# Define composite indexes for the user_tasks table
Index("idx_user_tasks_owner_completed", UserTask.owner_user_id, UserTask.is_completed)
Index("idx_user_tasks_owner_created", UserTask.owner_user_id, UserTask.created_at.desc())
Index("idx_user_tasks_title", UserTask.title)  # Full-text search index would be ideal here