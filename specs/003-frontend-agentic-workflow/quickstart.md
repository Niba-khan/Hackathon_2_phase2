# Quickstart Guide: Frontend Interface & Agentic Workflow

## Overview
This guide provides instructions for setting up and running the frontend interface of the Todo Web Application, including authentication integration and agentic development workflow execution.

## Prerequisites
- Node.js 18+ (for Next.js frontend)
- npm or yarn package manager
- Git
- Access to the backend API (either local or remote)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd todo-web-frontend
```

### 2. Install Dependencies
```bash
cd frontend
npm install
```

### 3. Set Up Environment Variables
Create a `.env.local` file in the frontend directory with the following:
```
NEXT_PUBLIC_API_BASE_URL=<your-backend-api-url>
NEXTAUTH_SECRET=<your-jwt-secret>
NEXTAUTH_URL=<your-frontend-url>
```

### 4. Run the Development Server
```bash
npm run dev
```

The application will be available at `http://localhost:3000`.

## Key Features
- Responsive Todo interface using Next.js App Router
- Authentication flows (signup, signin, logout) integrated with Better Auth
- Protected routes based on authentication state
- JWT-based API communication
- User isolation - users can only access their own tasks

## Agentic Development Workflow
This project follows the Agentic Dev Stack workflow:
1. **Spec**: Feature specifications define WHAT users need
2. **Plan**: Technical implementation plans define HOW to build
3. **Tasks**: Detailed tasks break implementation into executable units
4. **Implement**: Code generation via qwen (no manual coding)

All work in this project was generated following this workflow with no manual coding performed.

## Running Tests
To run frontend tests:
```bash
npm run test
```

## Building for Production
To create a production build:
```bash
npm run build
```

## API Integration
The frontend communicates with the backend API using JWT-based authentication:
- All authenticated requests include `Authorization: Bearer <token>` header
- Authentication state is managed through React context
- API client automatically handles token attachment and 401 responses

## Troubleshooting
- If authentication isn't working, verify that your backend is running and accessible
- If API calls return 401 errors, check that your JWT token is valid and not expired
- For UI responsiveness issues, verify that your components are properly responsive

## Next Steps
1. Explore the application at `http://localhost:3000`
2. Register a new account or log in
3. Create and manage your todo tasks
4. Review the agentic development workflow artifacts in the specs/ directory