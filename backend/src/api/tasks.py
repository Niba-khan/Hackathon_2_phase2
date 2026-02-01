from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database import get_session
from models.user_optimized import User
from models.user_task_optimized import UserTask, UserTaskCreate, UserTaskUpdate, UserTaskRead
from services.auth_service import validate_user_session
from typing import List, Dict, Any

router = APIRouter()

@router.get("/", response_model=List[UserTaskRead])
def get_user_tasks(
    current_user: User = Depends(validate_user_session),
    limit: int = 20,
    offset: int = 0,
    status_filter: str = "all",
    db_session: Session = Depends(get_session)
):
    """
    Retrieve all tasks for the authenticated user (user isolation enforced).
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Build query to get only tasks belonging to the current user
    query = select(UserTask).where(UserTask.owner_user_id == current_user.id)

    # Apply status filter if specified
    if status_filter == "completed":
        query = query.where(UserTask.is_completed == True)
    elif status_filter == "pending":
        query = query.where(UserTask.is_completed == False)
    # If "all" or any other value, don't apply additional filter

    # Apply pagination
    query = query.offset(offset).limit(limit)

    tasks = db_session.exec(query).all()

    return tasks


@router.post("/", response_model=UserTaskRead)
def create_user_task(
    task_create: UserTaskCreate,
    current_user: User = Depends(validate_user_session),
    db_session: Session = Depends(get_session)
):
    """
    Create a new task for the authenticated user (user isolation enforced).
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create the task with the current user as the owner
    task = UserTask(
        title=task_create.title,
        description=task_create.description,
        is_completed=task_create.is_completed,
        owner_user_id=current_user.id
    )

    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)

    return task


@router.get("/{task_id}", response_model=UserTaskRead)
def get_specific_task(
    task_id: str,
    current_user: User = Depends(validate_user_session),
    db_session: Session = Depends(get_session)
):
    """
    Retrieve a specific task by ID for the authenticated user (user isolation enforced).
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Find the task and ensure it belongs to the current user
    task = db_session.exec(
        select(UserTask)
        .where(UserTask.id == task_id)
        .where(UserTask.owner_user_id == current_user.id)
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    return task


@router.put("/{task_id}", response_model=UserTaskRead)
def update_user_task(
    task_id: str,
    task_update: UserTaskUpdate,
    current_user: User = Depends(validate_user_session),
    db_session: Session = Depends(get_session)
):
    """
    Update a specific task by ID for the authenticated user (user isolation enforced).
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Find the task and ensure it belongs to the current user
    task = db_session.exec(
        select(UserTask)
        .where(UserTask.id == task_id)
        .where(UserTask.owner_user_id == current_user.id)
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Update task properties with provided values
    if task_update.title is not None:
        task.title = task_update.title
    if task_update.description is not None:
        task.description = task_update.description
    if task_update.is_completed is not None:
        task.is_completed = task_update.is_completed

    # Update the timestamp
    task.updated_at = datetime.utcnow()

    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)

    return task


@router.delete("/{task_id}")
def delete_user_task(
    task_id: str,
    current_user: User = Depends(validate_user_session),
    db_session: Session = Depends(get_session)
):
    """
    Delete a specific task by ID for the authenticated user (user isolation enforced).
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Find the task and ensure it belongs to the current user
    task = db_session.exec(
        select(UserTask)
        .where(UserTask.id == task_id)
        .where(UserTask.owner_user_id == current_user.id)
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    db_session.delete(task)
    db_session.commit()

    return {"message": "Task deleted successfully"}