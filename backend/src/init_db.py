"""
Script to initialize the database tables.
"""
from sqlmodel import SQLModel
from database import engine
from models.user import User
from models.todo_task_optimized import TodoTask
from models.jwt_token_optimized import JWTToken
from models.auth_session_optimized import AuthenticationSession
from models.user_task_optimized import UserTask


def create_tables():
    """Create all database tables."""
    print("Creating database tables...")
    SQLModel.metadata.create_all(engine)
    print("Database tables created successfully!")


def create_indexes():
    """Create all optimized indexes."""
    print("Creating optimized indexes...")
    from migrate_indexes import create_indexes as create_db_indexes
    create_db_indexes()


def init_database():
    """Initialize the database with tables and indexes."""
    create_tables()
    create_indexes()


if __name__ == "__main__":
    init_database()