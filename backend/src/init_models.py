"""
Initialize all models to resolve circular dependencies.
"""
import sys
import os
from pathlib import Path

# Add the backend/src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent))

# Import all models to register them with SQLModel
from models.user import User
from models.todo_task_optimized import TodoTask
from models.jwt_token_optimized import JWTToken
from models.auth_session_optimized import AuthenticationSession
from models.user_task_optimized import UserTask

# Now that all models are imported, the relationships should be resolved
print("All models imported successfully!")