# Data Model: Frontend Interface & Agentic Workflow

## Overview
This document defines the data models relevant to the frontend implementation of the Todo application, focusing on client-side representations of the entities that will be managed through the UI.

## Entity: User
Represents an authenticated user of the Todo application with associated authentication data and task ownership.

**Fields:**
- id: string - Unique identifier for the user
- email: string - User's email address for authentication
- email_verified: boolean - Whether the user's email has been verified
- created_at: string (ISO date) - Timestamp when the user account was created
- updated_at: string (ISO date) - Timestamp when the user account was last updated

**Client-side validation rules:**
- Email must be a valid email format
- Email must match the format expected by the backend

## Entity: Todo Item
Represents an individual task with properties such as title, description, completion status, and timestamps.

**Fields:**
- id: string (UUID) - Unique identifier for the task
- title: string - Title of the task (required, max 255 chars)
- description: string (optional) - Detailed description of the task
- is_completed: boolean - Whether the task is completed (default: false)
- created_at: string (ISO date) - Timestamp when the task was created
- updated_at: string (ISO date) - Timestamp when the task was last updated
- owner_user_id: string (UUID) - Reference to the user who owns this task

**Client-side validation rules:**
- Title must not be empty
- Title must be less than 255 characters
- Only the owning user can modify the task (enforced by backend)

## Entity: Authentication Session
Represents the user's authenticated state managed by Better Auth with JWT token information.

**Fields:**
- user: User object - Information about the authenticated user
- access_token: string - JWT access token for API authentication
- token_type: string - Type of token (typically "Bearer")
- expires_in: number - Number of seconds until token expiration
- refresh_token: string (optional) - Refresh token for obtaining new access tokens

**Validation rules:**
- Access token must be present when authenticated
- Token must not be expired (client should check expiration)
- User information must be consistent with token claims

## Entity: API Request
Represents authenticated communication between frontend and backend using JWT-based Authorization headers.

**Fields:**
- url: string - The API endpoint URL
- method: string - HTTP method (GET, POST, PUT, DELETE)
- headers: object - Request headers including Authorization
- body: object (optional) - Request payload for POST/PUT requests
- authenticated: boolean - Whether the request includes authentication

**Client-side handling:**
- Authorization header must be formatted as "Bearer {access_token}"
- All authenticated requests must include the JWT token
- Unauthenticated requests should not include Authorization header

## Entity: UI Component State
Represents the state of frontend UI components that enable user interaction with the Todo application.

**Fields:**
- loading: boolean - Whether the component is currently loading data
- error: string (optional) - Error message if an operation failed
- success: string (optional) - Success message if an operation succeeded
- formData: object - Current values in form fields
- tasks: Array of Todo Item objects - List of tasks displayed in the UI

**Validation rules:**
- Loading state should prevent duplicate submissions
- Error messages should be cleared when new operations begin
- Form data should be validated before submission

## Entity: Route Guard Configuration
Represents the protection mechanism that restricts access to frontend routes based on authentication state.

**Fields:**
- path: string - The route path to protect
- requiresAuth: boolean - Whether authentication is required to access this route
- redirectIfNotAuth: string - Where to redirect if user is not authenticated
- allowedRoles: Array of strings (optional) - Roles allowed to access this route (not applicable for this implementation)

**Validation rules:**
- Routes requiring auth should redirect to login if user is not authenticated
- Protected routes should verify authentication state before rendering
- Public routes should be accessible without authentication