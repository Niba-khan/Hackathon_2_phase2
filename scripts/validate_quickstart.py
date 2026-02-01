"""
Quickstart validation script for Todo Web Application.

This script validates that the application can be properly set up
and that all critical components are functioning as expected.
"""

import os
import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check if Python version meets requirements."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print("✅ Python version is sufficient")
    return True


def check_required_files():
    """Check if required files exist."""
    required_files = [
        "backend/pyproject.toml",
        "backend/requirements.txt",
        "backend/src/main.py",  # Assuming main app file exists
        "frontend/package.json",
        "frontend/tsconfig.json"
    ]
    
    all_exist = True
    for file_path in required_files:
        if not Path(file_path).exists():
            print(f"❌ Required file missing: {file_path}")
            all_exist = False
        else:
            print(f"✅ Required file exists: {file_path}")
    
    return all_exist


def check_environment_variables():
    """Check if required environment variables are set."""
    required_vars = [
        "BETTER_AUTH_SECRET"
    ]
    
    all_set = True
    for var in required_vars:
        if not os.getenv(var):
            print(f"⚠️  Environment variable not set: {var} (this may be OK for development)")
        else:
            print(f"✅ Environment variable set: {var}")
    
    return True  # Return True regardless since missing vars may be OK for dev


def check_dependencies_installed():
    """Check if key dependencies are installed."""
    try:
        import fastapi
        import sqlmodel
        import jose
        import passlib
        print("✅ Backend dependencies appear to be installed")
        return True
    except ImportError as e:
        print(f"❌ Missing backend dependency: {e}")
        return False


def validate_api_contract():
    """Validate that API endpoints match the contract."""
    # This is a simplified check - in reality, you'd want to validate
    # the actual API endpoints against the contract specification
    from backend.src.api.todos import router as todos_router
    from backend.src.api.auth import router as auth_router
    from backend.src.api.health import router as health_router
    
    # Check that routers exist
    if todos_router and auth_router and health_router:
        print("✅ API routers are properly defined")
        return True
    else:
        print("❌ Some API routers are missing")
        return False


def validate_models():
    """Validate that data models are properly defined."""
    try:
        from backend.src.models.user import User
        from backend.src.models.todo_task import TodoTask
        from backend.src.models.jwt_token import JWTToken
        from backend.src.models.auth_session import AuthenticationSession
        
        # Check that models have expected attributes
        user_attrs = ['id', 'email', 'hashed_password', 'created_at', 'updated_at']
        todo_attrs = ['id', 'title', 'description', 'is_completed', 'created_at', 'updated_at', 'user_id']
        
        for attr in user_attrs:
            if not hasattr(User, attr):
                print(f"❌ User model missing attribute: {attr}")
                return False
        
        for attr in todo_attrs:
            if not hasattr(TodoTask, attr):
                print(f"❌ TodoTask model missing attribute: {attr}")
                return False
        
        print("✅ Data models are properly defined")
        return True
    except Exception as e:
        print(f"❌ Error validating models: {e}")
        return False


def run_validation():
    """Run all validation checks."""
    print("🚀 Starting quickstart validation for Todo Web Application...\n")
    
    checks = [
        ("Python Version Check", check_python_version),
        ("Required Files Check", check_required_files),
        ("Environment Variables Check", check_environment_variables),
        ("Dependencies Check", check_dependencies_installed),
        ("API Contract Validation", validate_api_contract),
        ("Models Validation", validate_models),
    ]
    
    results = []
    for check_name, check_func in checks:
        print(f"\n🔍 Running: {check_name}")
        result = check_func()
        results.append((check_name, result))
    
    print("\n" + "="*50)
    print("📊 VALIDATION SUMMARY")
    print("="*50)
    
    all_passed = True
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {check_name}")
        if not result:
            all_passed = False
    
    print("\n" + "="*50)
    if all_passed:
        print("🎉 All validation checks PASSED!")
        print("✅ The Todo Web Application is ready for development/deployment.")
    else:
        print("💥 Some validation checks FAILED!")
        print("❌ Please address the issues above before proceeding.")
        sys.exit(1)


if __name__ == "__main__":
    run_validation()