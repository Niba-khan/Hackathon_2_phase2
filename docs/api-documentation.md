# Todo Web Application - API Documentation

## Overview
The Todo Web Application is a full-stack web application that allows users to create, view, update, and delete personal todo tasks with proper authentication and authorization.

## Technology Stack
- **Frontend**: Next.js 16+ (App Router)
- **Backend**: Python FastAPI
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens

## API Endpoints

### Authentication Endpoints

#### POST /auth/register
Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Responses:**
- `201 Created` - User successfully registered
- `400 Bad Request` - Invalid input data
- `409 Conflict` - Email already exists

#### POST /auth/login
Authenticate user and return JWT token.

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
  "token_type": "bearer"
}
```

**Responses:**
- `200 OK` - Login successful
- `400 Bad Request` - Invalid input data
- `401 Unauthorized` - Invalid credentials

#### POST /auth/logout
Invalidate the current user session.

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Responses:**
- `200 OK` - Logout successful
- `401 Unauthorized` - Invalid or expired token

### Todo Management Endpoints

#### POST /todos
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
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, and fruits",
  "is_completed": false,
  "created_at": "2026-01-09T10:00:00Z",
  "updated_at": "2026-01-09T10:00:00Z",
  "user_id": "123e4567-e89b-12d3-a456-426614174111"
}
```

**Responses:**
- `201 Created` - Task successfully created
- `400 Bad Request` - Invalid input data
- `401 Unauthorized` - Invalid or expired token

#### GET /todos
Retrieve all todo tasks for the authenticated user.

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
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "title": "Buy groceries",
      "description": "Milk, bread, eggs, and fruits",
      "is_completed": false,
      "created_at": "2026-01-09T10:00:00Z",
      "updated_at": "2026-01-09T10:00:00Z",
      "user_id": "123e4567-e89b-12d3-a456-426614174111"
    }
  ],
  "total_count": 1,
  "limit": 20,
  "offset": 0
}
```

**Responses:**
- `200 OK` - Tasks retrieved successfully
- `401 Unauthorized` - Invalid or expired token

#### GET /todos/{task_id}
Retrieve a specific todo task by ID for the authenticated user.

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Path Parameters:**
- `task_id`: UUID of the task to retrieve

**Response:**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, and fruits",
  "is_completed": false,
  "created_at": "2026-01-09T10:00:00Z",
  "updated_at": "2026-01-09T10:00:00Z",
  "user_id": "123e4567-e89b-12d3-a456-426614174111"
}
```

**Responses:**
- `200 OK` - Task retrieved successfully
- `401 Unauthorized` - Invalid or expired token
- `404 Not Found` - Task does not exist or does not belong to user

#### PUT /todos/{task_id}
Update a specific todo task by ID for the authenticated user.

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
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Buy groceries (updated)",
  "description": "Milk, bread, eggs, fruits, and vegetables",
  "is_completed": true,
  "created_at": "2026-01-09T10:00:00Z",
  "updated_at": "2026-01-09T11:30:00Z",
  "user_id": "123e4567-e89b-12d3-a456-426614174111"
}
```

**Responses:**
- `200 OK` - Task updated successfully
- `400 Bad Request` - Invalid input data
- `401 Unauthorized` - Invalid or expired token
- `404 Not Found` - Task does not exist or does not belong to user

#### DELETE /todos/{task_id}
Delete a specific todo task by ID for the authenticated user.

**Headers:**
```
Authorization: Bearer <jwt-token>
```

**Path Parameters:**
- `task_id`: UUID of the task to delete

**Responses:**
- `204 No Content` - Task deleted successfully
- `401 Unauthorized` - Invalid or expired token
- `404 Not Found` - Task does not exist or does not belong to user

## Error Response Format
All error responses follow this format:
```json
{
  "detail": "Human-readable error message"
}
```

## Security Considerations
- All endpoints require JWT authentication
- Users can only access their own tasks
- JWT tokens are validated on each request
- Tokens expire after a set period (configurable)