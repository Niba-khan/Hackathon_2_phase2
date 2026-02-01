from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool
from sqlmodel import create_engine as sqlmodel_create_engine
import os
from dotenv import load_dotenv

load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://user:password@localhost/dbname"
)

# Create the engine with connection pooling
engine = sqlmodel_create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,    # Recycle connections after 5 minutes
)