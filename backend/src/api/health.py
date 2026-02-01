from fastapi import APIRouter
from datetime import datetime
import logging

# Set up logger
logger = logging.getLogger(__name__)

router = APIRouter(tags=["health"])

@router.get("/")
async def health_check():
    """
    Health check endpoint to monitor application status.
    Returns basic information about the application's health.
    """
    logger.info("Health check endpoint accessed")
    
    # In a real application, you might check database connectivity,
    # external service availability, etc.
    # For now, we'll return a simple health status
    
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Todo Web Application API",
        "version": "1.0.0"
    }

@router.get("/ready")
async def readiness_check():
    """
    Readiness check endpoint to determine if the application is ready to serve traffic.
    """
    logger.info("Readiness check endpoint accessed")
    
    # In a real application, you would check if all required services
    # are available before returning ready
    return {
        "status": "ready",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Todo Web Application API"
    }

@router.get("/live")
async def liveness_check():
    """
    Liveness check endpoint to determine if the application is alive and running.
    """
    logger.info("Liveness check endpoint accessed")
    
    # In a real application, this would check if the application
    # is running and not in a corrupted state
    return {
        "status": "alive",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Todo Web Application API"
    }