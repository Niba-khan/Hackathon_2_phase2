from sqlmodel import SQLModel, Field
from typing import Optional
import uuid
from datetime import datetime

class UserTaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    is_completed: bool = Field(default=False)

class UserTask(UserTaskBase, table=True):
    __tablename__ = "user_tasks"
    __table_args__ = {"extend_existing": True}

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    owner_user_id: uuid.UUID = Field(foreign_key="users.id")

class UserTaskRead(UserTaskBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    owner_user_id: uuid.UUID

class UserTaskCreate(UserTaskBase):
    pass

class UserTaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None