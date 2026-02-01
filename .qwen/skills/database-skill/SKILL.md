---
name: database-skill
description: Design and manage databases including schema design, table creation, and migrations. Use for backend and full-stack applications.
---

# Database Design & Migrations

## Instructions

1. **Schema design**
   - Identify entities and relationships
   - Normalize data (avoid redundancy)
   - Define primary and foreign keys

2. **Table creation**
   - Use appropriate data types
   - Apply constraints (NOT NULL, UNIQUE, DEFAULT)
   - Add indexes for performance

3. **Migrations**
   - Create versioned migration files
   - Support up and down migrations
   - Ensure backward compatibility

4. **Data integrity**
   - Enforce referential integrity
   - Use transactions where needed
   - Handle cascading rules carefully

## Best Practices
- Use clear and consistent naming conventions
- Keep schemas simple and scalable
- Never modify production data without migrations
- Test migrations in a staging environment
- Document schema changes clearly

## Example Structure
```sql
-- Users table
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Migration example
ALTER TABLE users ADD COLUMN is_active BOOLEAN DEFAULT true;
