"""
Test script to debug the registration issue.
"""
import sys
import os
from pathlib import Path

# Add the backend/src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent))

from sqlmodel import Session
from database import engine
from models.user import UserCreate
from services.auth_service import AuthService

def test_registration():
    """Test user registration directly."""
    print("Testing user registration...")
    
    # Create a database session
    with Session(engine) as session:
        auth_service = AuthService(db_session=session)
        
        # Create a user
        user_data = UserCreate(email="test@example.com", password="password123")
        
        try:
            user = auth_service.create_user(user_data)
            print(f"User created successfully: {user.email}")
            return user
        except Exception as e:
            print(f"Error creating user: {e}")
            import traceback
            traceback.print_exc()
            return None

if __name__ == "__main__":
    test_registration()