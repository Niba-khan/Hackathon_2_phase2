# Data Model: Todo Web Application

## Overview
This document defines the data models for the Todo Web Application, based on the feature specification and constitutional requirements.

## Entity: User
Represents a registered user of the todo application with authentication credentials and personal task list.

**Fields:**
- id: UUID (Primary Key) - Unique identifier for the user
- email: String (Unique, Required) - User's email address for authentication
- hashed_password: String (Required) - Hashed password for authentication
- created_at: DateTime - Timestamp when the user account was created
- updated_at: DateTime - Timestamp when the user account was last updated
- is_active: Boolean (Default: True) - Whether the user account is active

**Relationships:**
- todos: One-to-Many relationship with TodoTask (User has many TodoTasks)

**Validation rules:**
- Email must be a valid email format
- Password must meet minimum security requirements
- Email must be unique across all users

## Entity: TodoTask
Represents an individual task with properties such as title, description, completion status, creation date, and owner (user reference).

**Fields:**
- id: UUID (Primary Key) - Unique identifier for the task
- title: String (Required, Max 255 chars) - Title of the task
- description: Text (Optional) - Detailed description of the task
- is_completed: Boolean (Default: False) - Whether the task is completed
- created_at: DateTime - Timestamp when the task was created
- updated_at: DateTime - Timestamp when the task was last updated
- user_id: UUID (Foreign Key) - Reference to the user who owns this task

**Relationships:**
- user: Many-to-One relationship with User (TodoTask belongs to one User)

**Validation rules:**
- Title must not be empty
- User_id must reference an existing user
- Only the owning user can modify the task

## Entity: JWTToken
Represents the authentication token issued to users upon successful login, used to authenticate API requests.

**Fields:**
- token_hash: String (Primary Key) - Hash of the JWT token for lookup
- user_id: UUID (Foreign Key) - Reference to the user this token belongs to
- expires_at: DateTime - Expiration timestamp for the token
- created_at: DateTime - Timestamp when the token was issued
- is_revoked: Boolean (Default: False) - Whether the token has been revoked

**Relationships:**
- user: Many-to-One relationship with User (JWTToken belongs to one User)

**Validation rules:**
- Token hash must be unique
- Expiration date must be in the future
- Only valid for the associated user

## Entity: AuthenticationSession
Represents the user's authenticated state in the application, managed by Better Auth.

**Fields:**
- session_id: UUID (Primary Key) - Unique identifier for the session
- user_id: UUID (Foreign Key) - Reference to the user this session belongs to
- jwt_token_hash: String (Foreign Key) - Reference to the JWT token for this session
- created_at: DateTime - Timestamp when the session was created
- last_accessed_at: DateTime - Timestamp when the session was last used
- expires_at: DateTime - Expiration timestamp for the session

**Relationships:**
- user: Many-to-One relationship with User (AuthenticationSession belongs to one User)
- jwt_token: Many-to-One relationship with JWTToken (AuthenticationSession uses one JWTToken)

**Validation rules:**
- Session ID must be unique
- Associated user and token must be valid
- Session must not be expired to be valid