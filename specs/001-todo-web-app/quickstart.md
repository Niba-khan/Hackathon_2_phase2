# Quickstart Guide: Todo Web Application

## Overview
This guide provides a quick way to set up and run the Todo Web Application locally for development and testing.

## Prerequisites
- Node.js 18+ (for Next.js frontend)
- Python 3.11+ (for FastAPI backend)
- PostgreSQL-compatible database (Neon Serverless PostgreSQL recommended)
- Git

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd todo-web-application
```

### 2. Set Up Backend (FastAPI)
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file in the backend directory with the following:
   ```
   DATABASE_URL=postgresql://username:password@host:port/database_name
   BETTER_AUTH_SECRET=your-super-secret-jwt-key-here
   JWT_ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. Run database migrations:
   ```bash
   alembic upgrade head
   ```

6. Start the backend server:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

### 3. Set Up Frontend (Next.js)
1. Navigate to the frontend directory:
   ```bash
   cd ../frontend  # From backend directory
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   Create a `.env.local` file in the frontend directory with the following:
   ```
   NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
   NEXTAUTH_SECRET=your-super-secret-jwt-key-here
   NEXTAUTH_URL=http://localhost:3000
   ```

4. Start the frontend development server:
   ```bash
   npm run dev
   ```

### 4. Access the Application
1. The frontend will be available at: `http://localhost:3000`
2. The backend API will be available at: `http://localhost:8000`
3. The API documentation will be available at: `http://localhost:8000/docs`

## Running Tests
### Backend Tests
From the backend directory:
```bash
pytest
```

### Frontend Tests
From the frontend directory:
```bash
npm run test
```

## Key Features
- User authentication with JWT tokens
- Create, read, update, and delete personal todo tasks
- Secure API endpoints requiring authentication
- User isolation - users can only access their own tasks
- Responsive UI for task management

## Troubleshooting
- If you encounter JWT-related errors, ensure the `BETTER_AUTH_SECRET` is identical in both frontend and backend environments
- If database connections fail, verify your PostgreSQL connection string is correct
- If API calls return 401 Unauthorized, ensure your JWT token is valid and not expired

## Next Steps
1. Explore the API documentation at `/docs`
2. Register a new user account
3. Create your first todo task
4. Review the API contract documentation in `/contracts/api-contract.md`