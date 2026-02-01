"""
Authentication utilities module.
This file provides authentication-related functions that can be imported by other modules.
"""

# Import the get_current_user function from the middleware
from middleware.auth_middleware import get_current_user

__all__ = ["get_current_user"]