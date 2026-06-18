# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a fully functional REST API using the FastAPI framework in Python, learning how to define routes, handle request/response models, and work with path and query parameters.

## 📝 Tasks

### 🛠️ Create a Basic FastAPI Application

#### Description
Set up a FastAPI application with a root endpoint and at least one data endpoint. Run the app using Uvicorn and verify it works in the browser or with a tool like `curl`.

#### Requirements
Completed program should:

- Import and instantiate a `FastAPI` app
- Define a `GET /` route that returns a welcome message as JSON
- Define a `GET /items` route that returns a list of at least 3 sample items
- Be runnable with `uvicorn main:app --reload`


### 🛠️ Add Path and Query Parameters

#### Description
Extend your API to support retrieving a single item by its ID using a path parameter, and filtering items using a query parameter.

#### Requirements
Completed program should:

- Define a `GET /items/{item_id}` route that returns a single item by its numeric ID
- Return a `404` HTTP error with a descriptive message if the item is not found
- Accept an optional `q` query parameter on `GET /items` to filter items by name
- Return only items whose name contains the query string (case-insensitive)


### 🛠️ Use Pydantic Models for Request and Response

#### Description
Add a `POST /items` endpoint that accepts a new item in the request body, validated using a Pydantic model.

#### Requirements
Completed program should:

- Define a `Item` Pydantic model with at least `id` (int), `name` (str), and `price` (float) fields
- Accept a `POST /items` request with a JSON body matching the `Item` model
- Append the new item to the in-memory list and return the created item
- Return a `400` HTTP error if an item with the same ID already exists
