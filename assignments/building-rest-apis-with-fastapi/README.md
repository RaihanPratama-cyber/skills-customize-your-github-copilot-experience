# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn how to build a REST API with the FastAPI framework by creating endpoints that create, read, update, and delete data, with validation and clear error responses.

## 📝 Tasks

### 🛠️ Create Your First FastAPI Endpoint

#### Description

Set up a FastAPI application in `starter-code.py` and create a welcome endpoint that confirms your API is running.

#### Requirements

Completed program should:

- Create a FastAPI app instance
- Respond to `GET /` with a JSON welcome message
- Run locally with `uvicorn starter-code:app --reload` (rename the file or adjust the command as needed)
- Show the automatic documentation at `/docs`

Example response:

```json
{"message": "Welcome to my FastAPI application!"}
```

### 🛠️ Build CRUD Endpoints for Items

#### Description

Add endpoints to manage a collection of items stored in memory. Each item has an `id`, a `name`, and a `description`.

#### Requirements

Completed program should:

- `GET /items` returns the list of all items
- `GET /items/{item_id}` returns a single item by its ID
- `POST /items` creates a new item and returns it
- `PUT /items/{item_id}` updates an existing item
- `DELETE /items/{item_id}` removes an item and confirms the deletion
- Use a Pydantic model to define the item structure

### 🛠️ Add Validation and Error Handling

#### Description

Make your API robust by validating incoming data and returning helpful errors when something goes wrong.

#### Requirements

Completed program should:

- Require a non-empty `name` for every item using Pydantic validation
- Return a `404` error with a clear message when an item ID does not exist
- Return the correct status code when an item is created (`201`) or deleted (`204` or a confirmation message)
- Test every endpoint using the interactive documentation at `/docs` and fix any errors you find
