from sqlmodel import create_engine
from sqlalchemy.pool import QueuePool
from utils.logging import app_logger
from config import settings
import os


# Configure engine with optimized settings for Neon Serverless PostgreSQL
pool_size = int(os.getenv("DB_POOL_SIZE", "5"))
max_overflow = int(os.getenv("DB_MAX_OVERFLOW", "10"))
pool_timeout = int(os.getenv("DB_POOL_TIMEOUT", "30"))
pool_recycle = int(os.getenv("DB_POOL_RECYCLE", "3600"))  # 1 hour
pool_pre_ping = os.getenv("DB_POOL_PRE_PING", "True").lower() == "true"

engine = create_engine(
    settings.DATABASE_URL,
    poolclass=QueuePool,
    pool_size=pool_size,
    max_overflow=max_overflow,
    pool_timeout=pool_timeout,
    pool_recycle=pool_recycle,
    pool_pre_ping=pool_pre_ping,
    echo=(os.getenv("DB_ECHO_QUERIES", "False").lower() == "true"),
    connect_args={
        "connect_timeout": 10,
        # Additional Neon-specific settings
        "options": "-c statement_timeout=30000"  # 30 second timeout
    }
)


from contextlib import contextmanager
from typing import Generator


@contextmanager
def get_session() -> Generator:
    """
    Get a database session with proper connection pooling.
    This function can be used as a FastAPI dependency.
    """
    from sqlmodel import Session
    with Session(engine) as session:
        yield session


def get_sync_session():
    """
    Get a synchronous database session.
    Useful for background tasks or CLI operations.
    """
    from sqlmodel import Session
    with Session(engine) as session:
        return session