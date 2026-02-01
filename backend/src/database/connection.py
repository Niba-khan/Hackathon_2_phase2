from sqlmodel import create_engine, Session
from sqlalchemy.pool import QueuePool
from tenacity import retry, stop_after_attempt, wait_exponential
import os
from dotenv import load_dotenv
import logging

load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")  # Use SQLite for testing if no DB specified

# Create the engine with connection pooling and retry settings
engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,  # Number of connection objects to maintain
    max_overflow=20,  # Number of connections that can be created beyond pool_size
    pool_pre_ping=True,  # Verify connections before using them
    pool_recycle=3600,  # Recycle connections after 1 hour
    echo=True  # Set to False in production
)

# Set up logger
logger = logging.getLogger(__name__)

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=4, max=10)
)
def get_session_with_retry():
    """
    Get a database session with retry logic.
    This function can be used as a FastAPI dependency.
    """
    try:
        session = Session(engine)
        # Test the connection
        session.exec("SELECT 1")
        return session
    except Exception as e:
        logger.error(f"Database connection failed: {str(e)}")
        # Close the session if it was created
        if 'session' in locals():
            session.close()
        # Re-raise the exception to trigger the retry
        raise e

def get_session():
    """
    Get a database session.
    This function can be used as a FastAPI dependency.
    """
    session = None
    try:
        session = get_session_with_retry()
        yield session
    except Exception as e:
        logger.error(f"Error in database session: {str(e)}")
        if session:
            session.rollback()
        raise
    finally:
        if session:
            session.close()