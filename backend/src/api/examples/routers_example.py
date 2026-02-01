"""
Examples of proper router setup for FastAPI applications
"""

from fastapi import APIRouter, Depends
from typing import List
from sqlmodel import Session

# Example 1: Basic router with tags
basic_router = APIRouter(prefix="/basic", tags=["basic"])

@basic_router.get("/")
def get_basic_info():
    """Basic endpoint example."""
    return {"message": "This is a basic endpoint"}

# Example 2: Router with authentication dependency
auth_router = APIRouter(prefix="/secure", tags=["authentication"])

def get_current_user():  # Placeholder for actual auth logic
    return {"id": 1, "username": "testuser"}

@auth_router.get("/profile", dependencies=[Depends(get_current_user)])
def get_profile(current_user=Depends(get_current_user)):
    """Protected endpoint example."""
    return {"user": current_user}

# Example 3: Router with database dependency
db_router = APIRouter(prefix="/data", tags=["database"])

def get_session():  # Placeholder for actual session logic
    pass

@db_router.get("/items", response_model=List[str])
def get_items(db: Session = Depends(get_session)):
    """Endpoint with database dependency."""
    return ["item1", "item2", "item3"]

# Example 4: Router with multiple methods
crud_router = APIRouter(prefix="/items", tags=["CRUD"])

@crud_router.get("/{item_id}")
def get_item(item_id: int):
    """Get a specific item."""
    return {"item_id": item_id}

@crud_router.post("/")
def create_item(name: str):
    """Create a new item."""
    return {"name": name, "id": 1}

@crud_router.put("/{item_id}")
def update_item(item_id: int, name: str):
    """Update an existing item."""
    return {"item_id": item_id, "name": name}

@crud_router.delete("/{item_id}")
def delete_item(item_id: int):
    """Delete an item."""
    return {"message": f"Item {item_id} deleted"}

# Example 5: Router with custom responses
response_router = APIRouter(prefix="/responses", tags=["responses"])

@response_router.get("/", responses={
    200: {"description": "Successful response"},
    404: {"description": "Item not found"}
})
def get_with_responses():
    """Endpoint with custom response documentation."""
    return {"status": "success"}