from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime
import uuid
from sqlalchemy import Index

if TYPE_CHECKING:
    from .user import User


class TodoTaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = Field(default=None)
    is_completed: bool = Field(default=False, index=True)  # Added index for filtering


class TodoTask(TodoTaskBase, table=True):
    __tablename__ = "todo_tasks"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for sorting/time-based queries
    updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)  # Added index for update tracking
    user_id: uuid.UUID = Field(foreign_key="users.id", index=True)  # Added index for JOINs and filtering

    # Relationship to User
    user: "User" = Relationship(back_populates="todos", sa_relationship_kwargs={"lazy": "selectin"})


class TodoTaskCreate(TodoTaskBase):
    pass


class TodoTaskRead(TodoTaskBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    user_id: uuid.UUID


class TodoTaskUpdate(SQLModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None)
    is_completed: Optional[bool] = Field(default=None)


# Define composite indexes for the todo_tasks table
Index("idx_todo_tasks_user_completed", TodoTask.user_id, TodoTask.is_completed)
Index("idx_todo_tasks_user_created", TodoTask.user_id, TodoTask.created_at.desc())