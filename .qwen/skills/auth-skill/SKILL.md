---
name: auth-skill
description: Handle secure user authentication flows including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Auth Skill – Secure Authentication

## Instructions

1. **User Signup**
   - Validate input (email, password, username)
   - Enforce strong password rules
   - Hash passwords before storing
   - Prevent duplicate accounts

2. **User Signin**
   - Verify credentials securely
   - Compare hashed passwords
   - Handle invalid login attempts
   - Return auth tokens on success

3. **Password Security**
   - Use industry-standard hashing (bcrypt/argon2)
   - Never store plain-text passwords
   - Support password reset flows
   - Protect against timing attacks

4. **JWT Authentication**
   - Generate access tokens
   - Support refresh tokens
   - Set token expiration
   - Verify tokens on protected routes

5. **Better Auth Integration**
   - Integrate Better Auth providers
   - Support email/password and OAuth
   - Handle sessions and token lifecycle
   - Follow Better Auth security guidelines

## Best Practices
- Always validate and sanitize inputs
- Use HTTPS-only cookies when possible
- Implement rate limiting on auth routes
- Store secrets in environment variables
- Follow OWASP authentication guidelines

## Example Structure
```ts
// Signup
POST /auth/signup
- Validate input
- Hash password
- Store user
- Return success response

// Signin
POST /auth/signin
- Verify credentials
- Generate JWT
- Return token

// Protected Route
GET /profile
- Verify JWT
- Return user data
