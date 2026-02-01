from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database import get_session
from models.user_optimized import User
from services.auth_service import validate_user_session
from typing import Dict, Any

router = APIRouter()

@router.get("/me", response_model=Dict[str, Any])
def get_current_user_profile(current_user: User = Depends(validate_user_session), db_session: Session = Depends(get_session)):
    """
    Retrieve the profile of the currently authenticated user.
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Return user profile data
    return {
        "id": str(current_user.id),
        "email": current_user.email,
        "created_at": current_user.created_at.isoformat(),
        "updated_at": current_user.updated_at.isoformat(),
        "email_verified": current_user.email_verified
    }