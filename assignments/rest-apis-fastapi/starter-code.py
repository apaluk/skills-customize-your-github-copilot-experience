from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# --- TODO: Define your Item model here ---
# class Item(BaseModel):
#     ...


# Sample in-memory data store
items = [
    # TODO: Add at least 3 sample items as dicts with id, name, and price
]


# --- Task 1: Basic Routes ---

@app.get("/")
def read_root():
    # TODO: Return a welcome message as JSON
    pass


@app.get("/items")
def get_items(q: Optional[str] = None):
    # TODO: Return the list of items
    # If `q` is provided, filter items whose name contains `q` (case-insensitive)
    pass


# --- Task 2: Path Parameters ---

@app.get("/items/{item_id}")
def get_item(item_id: int):
    # TODO: Find and return the item with the matching id
    # Raise a 404 HTTPException if not found
    pass


# --- Task 3: POST with Pydantic Model ---

@app.post("/items")
def create_item(item):  # TODO: Replace `item` parameter type with your Item model
    # TODO: Check if an item with the same id already exists (raise 400 if so)
    # TODO: Append the new item and return it
    pass
