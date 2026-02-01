
from fastapi import APIRouter
from . import api_router  # Import the main API router

router = APIRouter()
router.include_router(api_router)