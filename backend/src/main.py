import sys
import os
from pathlib import Path

# Add the backend/src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi_limiter import FastAPILimiter
import redis.asyncio as redis
from contextlib import asynccontextmanager

# Import the API router using absolute imports
from api import api_router
from middleware.security import SecurityHeadersMiddleware
from utils.exception_handlers import add_exception_handlers
from config import settings, get_allowed_origins

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize Redis connection for rate limiting
    try:
        redis_connection = redis.from_url(settings.REDIS_URL, encoding="utf8", decode_responses=True)
        # Test the connection
        await redis_connection.ping()
        print("Redis connection established for rate limiting")
        await FastAPILimiter.init(redis_connection)
        app.state.limiter = True
    except Exception as e:
        print(f"Warning: Could not connect to Redis for rate limiting: {e}")
        print("Continuing without rate limiting...")
        app.state.limiter = False
        redis_connection = None

    yield

    # Cleanup
    if redis_connection:
        await redis_connection.close()

# Initialize FastAPI app with proper configuration for docs
app = FastAPI(
    title="Authentication & Security Layer API",
    version="1.0.0",
    description="Secure API with authentication and task management",
    lifespan=lifespan,
    # Ensure docs are enabled explicitly
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Add CORS middleware - SECURITY: Restrict origins in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),  # Use configured origins
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    # SECURITY: Expose only necessary headers
    expose_headers=["Access-Control-Allow-Origin"]
)

# Add security middleware (but not for docs endpoints)
app.add_middleware(SecurityHeadersMiddleware)

# Include API routes
app.include_router(api_router, prefix="/api/v1")

# Add exception handlers
add_exception_handlers(app)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Authentication & Security Layer API"}

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "api"}

if __name__ == "__main__":
    import uvicorn
    # Enable auto-reload for development
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)