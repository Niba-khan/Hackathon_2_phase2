from sqlmodel import Session, select
from typing import List, Optional
from src.models.todo_task_optimized import TodoTask, TodoTaskCreate, TodoTaskUpdate
from src.models.user_optimized import User
from fastapi import HTTPException, status


class TodoService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_todo(self, todo_data: TodoTaskCreate, user_id: str) -> TodoTask:
        """Create a new todo task for a specific user."""
        try:
            with self.db_session.begin():
                todo = TodoTask(
                    title=todo_data.title,
                    description=todo_data.description,
                    is_completed=todo_data.is_completed,
                    user_id=user_id
                )

                self.db_session.add(todo)
                # Commit is handled by the transaction context
                self.db_session.refresh(todo)

                return todo
        except Exception as e:
            # The transaction will be automatically rolled back
            raise e

    def get_todos_by_user(
        self,
        user_id: str,
        limit: int = 20,
        offset: int = 0,
        status_filter: Optional[str] = None
    ) -> List[TodoTask]:
        """Get all todo tasks for a specific user with optional filtering."""
        query = select(TodoTask).where(TodoTask.user_id == user_id)

        # Apply status filter if provided
        if status_filter:
            if status_filter.lower() == "completed":
                query = query.where(TodoTask.is_completed == True)
            elif status_filter.lower() == "pending":
                query = query.where(TodoTask.is_completed == False)

        # Apply pagination
        query = query.offset(offset).limit(limit)

        return self.db_session.exec(query).all()

    def get_todo_by_id(self, todo_id: str, user_id: str) -> Optional[TodoTask]:
        """Get a specific todo task by ID for a specific user."""
        query = select(TodoTask).where(
            TodoTask.id == todo_id,
            TodoTask.user_id == user_id
        )
        return self.db_session.exec(query).first()

    def update_todo(self, todo_id: str, todo_data: TodoTaskUpdate, user_id: str) -> Optional[TodoTask]:
        """Update a specific todo task by ID for a specific user."""
        try:
            with self.db_session.begin():
                todo = self.get_todo_by_id(todo_id, user_id)
                if not todo:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Todo task not found or does not belong to user"
                    )

                # Update fields that are provided in the update data
                update_data = todo_data.dict(exclude_unset=True)
                for field, value in update_data.items():
                    setattr(todo, field, value)

                self.db_session.add(todo)
                # Commit is handled by the transaction context
                self.db_session.refresh(todo)

                return todo
        except HTTPException:
            # Re-raise HTTP exceptions
            raise
        except Exception as e:
            # The transaction will be automatically rolled back
            raise e

    def delete_todo(self, todo_id: str, user_id: str) -> bool:
        """Delete a specific todo task by ID for a specific user."""
        try:
            with self.db_session.begin():
                todo = self.get_todo_by_id(todo_id, user_id)
                if not todo:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Todo task not found or does not belong to user"
                    )

                self.db_session.delete(todo)
                # Commit is handled by the transaction context

                return True
        except HTTPException:
            # Re-raise HTTP exceptions
            raise
        except Exception as e:
            # The transaction will be automatically rolled back
            raise e