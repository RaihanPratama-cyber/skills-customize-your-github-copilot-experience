"""Starter code: Building REST APIs with FastAPI.

Install dependencies with: pip install fastapi uvicorn
Run with: uvicorn starter-code:app --reload
Then open http://127.0.0.1:8000/docs to test your endpoints.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Building REST APIs with FastAPI")


class Item(BaseModel):
    name: str = Field(..., min_length=1)
    description: str = ""


items = []


@app.get("/")
def read_root():
    return {"message": "Welcome to my FastAPI application!"}


# TODO: Add GET /items to return all items.
# TODO: Add GET /items/{item_id} with a 404 error for unknown IDs.
# TODO: Add POST /items (status 201) to create an item.
# TODO: Add PUT /items/{item_id} to update an item.
# TODO: Add DELETE /items/{item_id} to remove an item.
