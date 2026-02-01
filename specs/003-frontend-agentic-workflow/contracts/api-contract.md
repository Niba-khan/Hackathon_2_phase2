# API Contract: Todo Web Application Frontend Integration

## Overview
This document defines the API contracts for frontend integration with the Todo Web Application backend, based on functional requirements and constitutional constraints. The frontend will communicate with the backend exclusively via authenticated API calls using JWT-based Authorization headers.

## Authentication Requirements
All API endpoints (except authentication endpoints) require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt-token>
```

Unauthorized requests (missing or invalid token) will return `401 Unauthorized`.

## Base URL
```
https://api.todo-web-app.com/v1
```

## API Endpoints

### User Registration
**POST** `/auth/register`

Register a new user account via Better Auth.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response:**
```json
{
  "user": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "user@example.com",
    "created_at": "2026-01-09T10:00:00Z"
  },
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

**Responses:**
- `201 Created` - User successfully registered and authenticated
- `400 Bad Request` - Invalid input data
- `409 Conflict` - Email already exists

### User Login
**POST** `/auth/login`

Authenticate user via Better Auth and return JWT token.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 1800,
  "refresh_token": "dGhpcyBpcyBhIHJlZnJlc2gtdG9rZW4K"
}
```

**Responses:**
- `200 OK` - Login successful
- `400 Bad Request` - Invalid input data
- `401 Unauthorized` - Invalid credentials

### User Logout
**POST** `/auth/logout`

Invalidate the current user session via Better Auth.

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Response:**
```json
{
  "message": "Successfully logged out"
}
```

**Responses:**
- `200 OK` - Logout successful
- `401 Unauthorized` - Invalid or expired token

### Get User Profile
**GET** `/auth/me`

Retrieve the profile of the authenticated user.

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "created_at": "2026-01-09T10:00:00Z",
  "updated_at": "2026-01-09T11:30:00Z",
  "email_verified": true
}
```

**Responses:**
- `200 OK` - Profile retrieved successfully
- `401 Unauthorized` - Invalid or expired token

### Get User's Todo Tasks
**GET** `/todos`

Retrieve all todo tasks for the authenticated user (user isolation enforced).

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Query Parameters:**
- `limit` (optional): Number of tasks to return (default: 20, max: 100)
- `offset` (optional): Number of tasks to skip (default: 0)
- `status` (optional): Filter by completion status ("completed", "pending", "all"; default: "all")

**Response:**
```json
{
  "tasks": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174111",
      "title": "Sample Task",
      "description": "A sample task for demonstration",
      "is_completed": false,
      "created_at": "2026-01-09T10:00:00Z",
      "updated_at": "2026-01-09T10:00:00Z",
      "owner_user_id": "123e4567-e89b-12d3-a456-426614174000"
    }
  ],
  "total_count": 1,
  "limit": 20,
  "offset": 0
}
```

**Responses:**
- `200 OK` - Tasks retrieved successfully (only user's tasks returned)
- `401 Unauthorized` - Invalid or expired token

### Create Todo Task
**POST** `/todos`

Create a new todo task for the authenticated user.

**Headers:**
```
Authorization: Bearer <jwt-token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, and fruits",
  "is_completed": false
}
```

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174111",
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, and fruits",
  "is_completed": false,
  "created_at": "2026-01-09T10:00:00Z",
  "updated_at": "2026-01-09T10:00:00Z",
  "owner_user_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

**Responses:**
- `201 Created` - Task successfully created
- `400 Bad Request` - Invalid input data
- `401 Unauthorized` - Invalid or expired token

### Get Specific Todo Task
**GET** `/todos/{task_id}`

Retrieve a specific todo task by ID for the authenticated user (user isolation enforced).

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Path Parameters:**
- `task_id`: UUID of the task to retrieve

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174111",
  "title": "Sample Task",
  "description": "A sample task for demonstration",
  "is_completed": false,
  "created_at": "2026-01-09T10:00:00Z",
  "updated_at": "2026-01-09T10:00:00Z",
  "owner_user_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

**Responses:**
- `200 OK` - Task retrieved successfully (only if owned by user)
- `401 Unauthorized` - Invalid or expired token
- `403 Forbidden` - User does not own the requested task
- `404 Not Found` - Task does not exist

### Update Todo Task
**PUT** `/todos/{task_id}`

Update a specific todo task by ID for the authenticated user (user isolation enforced).

**Headers:**
```
Authorization: Bearer <jwt-token>
Content-Type: application/json
```

**Path Parameters:**
- `task_id`: UUID of the task to update

**Request Body:**
```json
{
  "title": "Buy groceries (updated)",
  "description": "Milk, bread, eggs, fruits, and vegetables",
  "is_completed": true
}
```

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174111",
  "title": "Buy groceries (updated)",
  "description": "Milk, bread, eggs, fruits, and vegetables",
  "is_completed": true,
  "created_at": "2026-01-09T10:00:00Z",
  "updated_at": "2026-01-09T11:30:00Z",
  "owner_user_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

**Responses:**
- `200 OK` - Task updated successfully
- `400 Bad Request` - Invalid input data
- `401 Unauthorized` - Invalid or expired token
- `403 Forbidden` - User does not own the requested task
- `404 Not Found` - Task does not exist

### Delete Todo Task
**DELETE** `/todos/{task_id}`

Delete a specific todo task by ID for the authenticated user (user isolation enforced).

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Path Parameters:**
- `task_id`: UUID of the task to delete

**Responses:**
- `204 No Content` - Task deleted successfully
- `401 Unauthorized` - Invalid or expired token
- `403 Forbidden` - User does not own the requested task
- `404 Not Found` - Task does not exist

## Error Response Format
All error responses follow this format:
```json
{
  "detail": "Human-readable error message"
}
```

## Security Considerations
- All endpoints (except /auth/register, /auth/login) require JWT authentication
- Users can only access their own tasks (enforced by backend)
- JWT tokens are validated on each request using shared secret
- Tokens expire after a set period (configurable)
- Sensitive data is not exposed in error messages