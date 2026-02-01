"""
Test script to debug the login issue.
"""
import sys
import os
from pathlib import Path

# Add the backend/src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent))

from sqlmodel import Session
from database import engine
from models.user import User
from services.auth_service import AuthService
from sqlmodel import select

def test_login():
    """Test user login directly."""
    print("Testing user login...")
    
    # Create a database session
    with Session(engine) as session:
        auth_service = AuthService(db_session=session)
        
        # Try to authenticate the user
        email = "testuser@example.com"
        password = "password123"
        
        try:
            user = auth_service.authenticate_user(email, password)
            if user:
                print(f"User authenticated successfully: {user.email}")
                
                # Create access token
                access_token = auth_service.create_access_token(str(user.id))
                print(f"Access token created: {access_token[:20]}...")
                
                return user, access_token
            else:
                print("Authentication failed - user not found or invalid password")
                # Let's check if the user exists
                existing_user = session.exec(select(User).where(User.email == email)).first()
                if existing_user:
                    print(f"User exists in DB: {existing_user.email}")
                    # Check if password verification works
                    is_valid = auth_service.verify_password(password, existing_user.hashed_password)
                    print(f"Password verification result: {is_valid}")
                else:
                    print("User does not exist in DB")
                return None, None
        except Exception as e:
            print(f"Error during authentication: {e}")
            import traceback
            traceback.print_exc()
            return None, None

if __name__ == "__main__":
    test_login()