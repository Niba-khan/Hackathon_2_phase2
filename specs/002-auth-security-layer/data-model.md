# Data Model: Authentication & Security Layer

## Overview
This document defines the data models for the Authentication & Security Layer, based on the feature specification and constitutional requirements.

## Entity: User
Represents a registered user of the application with authentication credentials.

**Fields:**
- id: UUID (Primary Key) - Unique identifier for the user
- email: String (Unique, Required) - User's email address for authentication
- hashed_password: String (Required) - Hashed password for authentication
- created_at: DateTime - Timestamp when the user account was created
- updated_at: DateTime - Timestamp when the user account was last updated
- is_active: Boolean (Default: True) - Whether the user account is active
- email_verified: Boolean (Default: False) - Whether the user's email has been verified

**Validation rules:**
- Email must be a valid email format
- Password must meet minimum security requirements
- Email must be unique across all users

## Entity: JWT Token
Represents the authentication token issued to users upon successful authentication, containing user identity and expiration information.

**Fields:**
- token_hash: String (Primary Key) - Hash of the JWT token for lookup
- user_id: UUID (Foreign Key) - Reference to the user this token belongs to
- expires_at: DateTime - Expiration timestamp for the token
- created_at: DateTime - Timestamp when the token was issued
- is_revoked: Boolean (Default: False) - Whether the token has been revoked
- token_type: String (Default: "access") - Type of token (access, refresh)

**Validation rules:**
- Token hash must be unique
- Expiration date must be in the future
- Only valid for the associated user

## Entity: Authentication Session
Represents the user's authenticated state in the application, managed by Better Auth.

**Fields:**
- session_id: UUID (Primary Key) - Unique identifier for the session
- user_id: UUID (Foreign Key) - Reference to the user this session belongs to
- jwt_token_hash: String (Foreign Key) - Reference to the JWT token for this session
- created_at: DateTime - Timestamp when the session was created
- last_accessed_at: DateTime - Timestamp when the session was last used
- expires_at: DateTime - Expiration timestamp for the session
- ip_address: String (Optional) - IP address of the client during session creation
- user_agent: String (Optional) - User agent string of the client during session creation

**Validation rules:**
- Session ID must be unique
- Associated user and token must be valid
- Session must not be expired to be valid

## Entity: Protected Resource
Represents any backend resource or API endpoint that requires authentication to access.

**Fields:**
- resource_id: UUID (Primary Key) - Unique identifier for the resource
- resource_type: String (Required) - Type of resource (API endpoint, data object, etc.)
- resource_identifier: String (Required) - Identifier for the specific resource
- owner_user_id: UUID (Foreign Key) - Reference to the user who owns this resource
- created_at: DateTime - Timestamp when the resource was created
- updated_at: DateTime - Timestamp when the resource was last updated

**Validation rules:**
- Owner user ID must reference a valid user
- Only the owner can access the resource (enforced by authorization layer)

## Entity: User Task
Represents a task that belongs to a specific user and can only be accessed by that user.

**Fields:**
- task_id: UUID (Primary Key) - Unique identifier for the task
- title: String (Required) - Title of the task
- description: Text (Optional) - Detailed description of the task
- is_completed: Boolean (Default: False) - Whether the task is completed
- created_at: DateTime - Timestamp when the task was created
- updated_at: DateTime - Timestamp when the task was last updated
- owner_user_id: UUID (Foreign Key) - Reference to the user who owns this task

**Validation rules:**
- Owner user ID must reference a valid user
- Only the owner can access or modify the task
- Title must not be empty