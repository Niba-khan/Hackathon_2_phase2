import html
import re
from typing import Union

def sanitize_input(input_str: Union[str, None]) -> Union[str, None]:
    """
    Sanitize user input to prevent XSS and other injection attacks
    """
    if input_str is None:
        return None
    
    # Remove HTML tags
    sanitized = html.escape(input_str)
    
    # Remove potentially dangerous characters
    sanitized = re.sub(r'[<>"\';]', '', sanitized)
    
    # Strip leading/trailing whitespace
    sanitized = sanitized.strip()
    
    return sanitized

def validate_email_format(email: str) -> bool:
    """
    Basic email format validation
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password_strength(password: str) -> bool:
    """
    Basic password strength validation
    """
    # At least 8 characters, contains uppercase, lowercase, digit
    if len(password) < 8:
        return False
    
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    
    return has_upper and has_lower and has_digit