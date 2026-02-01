---
name: backend-skill
description: Generate backend routes, handle HTTP requests/responses, and connect applications to databases securely and efficiently.
---

# Backend Development Skill

## Instructions

1. **Routing**
   - Create RESTful API routes (GET, POST, PUT, DELETE)
   - Use clear and consistent URL patterns
   - Separate routes by feature/module

2. **Request & Response Handling**
   - Parse request body, params, and query strings
   - Validate incoming data
   - Send proper HTTP status codes
   - Return structured JSON responses

3. **Database Integration**
   - Connect to database (SQL / NoSQL)
   - Perform CRUD operations
   - Use environment variables for DB credentials
   - Handle async database queries safely

4. **Error Handling**
   - Centralized error handling
   - Meaningful error messages
   - Avoid exposing sensitive details

## Best Practices
- Follow REST API standards
- Use async/await for database operations
- Validate and sanitize user input
- Keep controllers, routes, and services separate
- Secure routes where required (auth middleware)

## Example Structure
```js
// route
router.post("/users", createUser);

// controller
export const createUser = async (req, res) => {
  const { name, email } = req.body;

  const user = await User.create({ name, email });

  res.status(201).json({
    success: true,
    data: user
  });
};
