from fastapi import APIRouter
from . import auth  # Import the auth router
from . import auth_me  # Import the auth_me router
from . import tasks  # Import the tasks router
from . import todos  # Import the todos router
from . import health  # Import the health router

# Create the main API router
api_router = APIRouter()

# Include other routers
# The auth router doesn't need an additional prefix since it's already handled in the individual routes
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(auth_me.router, prefix="/auth", tags=["auth"])
api_router.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
api_router.include_router(todos.router, prefix="/todos", tags=["todos"])
api_router.include_router(health.router, prefix="/health", tags=["health"])