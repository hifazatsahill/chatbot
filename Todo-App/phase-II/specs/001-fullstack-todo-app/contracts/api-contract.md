# API Contract: Todo Application

## Overview
REST API for todo management with JWT-based authentication. All endpoints (except auth) require valid JWT token.

## Authentication
All endpoints except authentication routes require JWT token in Authorization header:
`Authorization: Bearer <jwt_token>`

## Endpoints

### Authentication Routes

#### POST /api/auth/register
Register a new user
- **Request Body**:
  ```json
  {
    "email": "string",
    "password": "string"
  }
  ```
- **Responses**:
  - 201: User created, returns JWT token
  - 400: Invalid input
  - 409: User already exists

#### POST /api/auth/login
Authenticate user and return JWT
- **Request Body**:
  ```json
  {
    "email": "string",
    "password": "string"
  }
  ```
- **Responses**:
  - 200: Successful login, returns JWT token
  - 401: Invalid credentials

### Task Management Routes

#### GET /api/{user_id}/tasks
Get all tasks for authenticated user
- **Path Parameters**: user_id (must match JWT)
- **Headers**: Authorization: Bearer <token>
- **Responses**:
  - 200: Array of tasks
  - 401: Unauthorized
  - 403: Forbidden (user_id mismatch)

#### POST /api/{user_id}/tasks
Create a new task
- **Path Parameters**: user_id (must match JWT)
- **Headers**: Authorization: Bearer <token>
- **Request Body**:
  ```json
  {
    "title": "string",
    "description": "string (optional)"
  }
  ```
- **Responses**:
  - 201: Task created
  - 400: Invalid input
  - 401: Unauthorized
  - 403: Forbidden (user_id mismatch)

#### GET /api/{user_id}/tasks/{id}
Get a specific task
- **Path Parameters**: user_id (must match JWT), id (task id)
- **Headers**: Authorization: Bearer <token>
- **Responses**:
  - 200: Task object
  - 401: Unauthorized
  - 403: Forbidden (user_id mismatch or task not owned)
  - 404: Task not found

#### PUT /api/{user_id}/tasks/{id}
Update a task
- **Path Parameters**: user_id (must match JWT), id (task id)
- **Headers**: Authorization: Bearer <token>
- **Request Body**:
  ```json
  {
    "title": "string",
    "description": "string (optional)",
    "completed": "boolean (optional)"
  }
  ```
- **Responses**:
  - 200: Updated task object
  - 400: Invalid input
  - 401: Unauthorized
  - 403: Forbidden (user_id mismatch or task not owned)
  - 404: Task not found

#### DELETE /api/{user_id}/tasks/{id}
Delete a task
- **Path Parameters**: user_id (must match JWT), id (task id)
- **Headers**: Authorization: Bearer <token>
- **Responses**:
  - 204: Task deleted
  - 401: Unauthorized
  - 403: Forbidden (user_id mismatch or task not owned)
  - 404: Task not found

#### PATCH /api/{user_id}/tasks/{id}/complete
Toggle task completion status
- **Path Parameters**: user_id (must match JWT), id (task id)
- **Headers**: Authorization: Bearer <token>
- **Request Body**:
  ```json
  {
    "completed": "boolean"
  }
  ```
- **Responses**:
  - 200: Updated task object
  - 400: Invalid input
  - 401: Unauthorized
  - 403: Forbidden (user_id mismatch or task not owned)
  - 404: Task not found