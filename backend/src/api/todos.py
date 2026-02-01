import logging
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session
from typing import List, Optional
from models.todo_task_optimized import TodoTask, TodoTaskCreate, TodoTaskRead, TodoTaskUpdate
from services.todo_service import TodoService
from database import get_session
from auth import get_current_user
from models.user_optimized import User

# Set up logger
logger = logging.getLogger(__name__)

router = APIRouter(tags=["todos"])


@router.post("/", response_model=TodoTaskRead, status_code=status.HTTP_201_CREATED)
async def create_todo(
    todo_data: TodoTaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_session)
):
    """
    Create a new todo task for the authenticated user.
    """
    logger.info(f"Creating new todo for user {current_user.id}")
    try:
        todo_service = TodoService(db_session=db)
        # Since TodoService methods are synchronous, we call them directly in the async endpoint
        # This is fine as long as the database operations are properly managed
        todo = todo_service.create_todo(todo_data, current_user.id)
        logger.info(f"Successfully created todo {todo.id} for user {current_user.id}")
        return todo
    except Exception as e:
        logger.error(f"Error creating todo for user {current_user.id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error creating todo: {str(e)}"
        )


@router.get("/", response_model=List[TodoTaskRead])
async def get_todos(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_session),
    limit: int = Query(20, ge=1, le=100, description="Number of tasks to return"),
    offset: int = Query(0, ge=0, description="Number of tasks to skip"),
    status_filter: Optional[str] = Query(
        "all",
        description="Filter by completion status (completed, pending, all)"
    )
):
    """
    Retrieve all todo tasks for the authenticated user.
    """
    logger.info(f"Retrieving todos for user {current_user.id}, limit={limit}, offset={offset}, status_filter={status_filter}")
    try:
        todo_service = TodoService(db_session=db)
        # Since TodoService methods are synchronous, we call them directly in the async endpoint
        todos = todo_service.get_todos_by_user(
            user_id=current_user.id,
            limit=limit,
            offset=offset,
            status_filter=status_filter if status_filter != "all" else None
        )
        logger.info(f"Successfully retrieved {len(todos)} todos for user {current_user.id}")
        return todos
    except Exception as e:
        logger.error(f"Error retrieving todos for user {current_user.id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error retrieving todos: {str(e)}"
        )


@router.get("/{todo_id}", response_model=TodoTaskRead)
async def get_todo(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_session)
):
    """
    Retrieve a specific todo task by ID for the authenticated user.
    """
    logger.info(f"Retrieving todo {todo_id} for user {current_user.id}")
    try:
        todo_service = TodoService(db_session=db)
        # Since TodoService methods are synchronous, we call them directly in the async endpoint
        todo = todo_service.get_todo_by_id(todo_id, current_user.id)
        if not todo:
            logger.warning(f"Todo {todo_id} not found for user {current_user.id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task does not exist or does not belong to user"
            )
        logger.info(f"Successfully retrieved todo {todo.id} for user {current_user.id}")
        return todo
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error retrieving todo {todo_id} for user {current_user.id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error retrieving todo: {str(e)}"
        )


@router.put("/{todo_id}", response_model=TodoTaskRead)
async def update_todo(
    todo_id: str,
    todo_data: TodoTaskUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_session)
):
    """
    Update a specific todo task by ID for the authenticated user.
    """
    logger.info(f"Updating todo {todo_id} for user {current_user.id}")
    try:
        todo_service = TodoService(db_session=db)
        # Since TodoService methods are synchronous, we call them directly in the async endpoint
        todo = todo_service.update_todo(todo_id, todo_data, current_user.id)
        logger.info(f"Successfully updated todo {todo.id} for user {current_user.id}")
        return todo
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error updating todo {todo_id} for user {current_user.id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error updating todo: {str(e)}"
        )


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_session)
):
    """
    Delete a specific todo task by ID for the authenticated user.
    """
    logger.info(f"Deleting todo {todo_id} for user {current_user.id}")
    try:
        todo_service = TodoService(db_session=db)
        # Since TodoService methods are synchronous, we call them directly in the async endpoint
        todo_service.delete_todo(todo_id, current_user.id)
        logger.info(f"Successfully deleted todo {todo_id} for user {current_user.id}")
        return
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error deleting todo {todo_id} for user {current_user.id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error deleting todo: {str(e)}"
        )