# Todo Web Application - Frontend

## API Client Configuration

The frontend uses a unified API client (`apiClient.ts`) to handle all backend communications including authentication and todo operations.

### Key Features:
- JWT token management with automatic storage in localStorage
- Automatic authorization header injection
- Proper error handling with 401 redirect to login
- Type-safe API calls using the defined TodoTask types

### Environment Variables:
- `NEXT_PUBLIC_API_BASE_URL`: Base URL for the backend API (defaults to `http://localhost:8000/api/v1`)

This is the frontend for the Todo Web Application built with Next.js 16 App Router.

## Issues Fixed

1. **CSS Styling**: Fixed Tailwind CSS and global.css integration
2. **Auth Context**: Fixed AuthProvider setup and context wrapping
3. **Import Paths**: Corrected all import paths for Next.js App Router
4. **Module Resolution**: Updated tsconfig.json for proper alias imports
5. **Runtime Errors**: Resolved "useAuth must be used within an AuthProvider" error

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   npm install
   ```

2. **Install Material UI and CSS Dependencies** (if not already installed):
   ```bash
   npm install @mui/material @mui/icons-material @emotion/react @emotion/styled autoprefixer
   ```

3. **Run the Development Server**:
   ```bash
   npm run dev
   ```

4. **Build for Production**:
   ```bash
   npm run build
   ```

## Project Structure

```
frontend/
├── src/
│   ├── app/                 # Next.js App Router pages
│   │   ├── login/           # Login page
│   │   ├── signup/          # Signup page
│   │   ├── todos/           # Todo management page
│   │   ├── layout.tsx       # Root layout with AuthProvider
│   │   └── page.tsx         # Home page
│   ├── context/             # React Context providers
│   │   └── AuthContext.tsx  # Authentication context
│   ├── types/               # TypeScript type definitions
│   │   ├── todo.ts          # Todo-related types
│   │   └── user.ts          # User-related types
│   ├── services/            # API service clients
│   │   └── todoApi.ts       # Todo API client
│   ├── components/          # Reusable UI components
│   │   ├── TodoForm.tsx     # Todo form component
│   │   ├── TodoList.tsx     # Todo list component
│   │   └── LogoutButton.tsx # Logout button component
│   └── global.css           # Global styles and Tailwind directives
├── tailwind.config.js       # Tailwind CSS configuration
├── postcss.config.js        # PostCSS configuration
├── tsconfig.json            # TypeScript configuration
└── package.json             # Project dependencies
```

## Key Fixes Applied

1. **Root Layout (`src/app/layout.tsx`)**:
   - Properly imports global CSS
   - Wraps children with AuthProvider at the root level
   - Uses correct import paths with alias (@)

2. **Auth Context (`src/context/AuthContext.tsx`)**:
   - Maintains proper state management
   - Handles authentication lifecycle
   - Provides login, register, and logout functions

3. **Login Page (`src/app/login/page.tsx`)**:
   - Uses correct import path for useAuth hook
   - Implements proper form handling
   - Redirects after successful authentication

4. **Signup Page (`src/app/signup/page.tsx`)**:
   - Uses correct import path for useAuth hook
   - Implements proper form validation
   - Redirects after successful registration

5. **Global Styles (`src/global.css`)**:
   - Includes Tailwind directives
   - Adds custom body styles

6. **Configuration Files**:
   - `tailwind.config.js`: Configured for proper content scanning
   - `postcss.config.js`: Set up for Tailwind processing
   - `tsconfig.json`: Added path aliases for easier imports

## Environment Variables

Create a `.env.local` file in the frontend directory with:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

## Troubleshooting

If you encounter issues:

1. **Clear Next.js cache**:
   ```bash
   rm -rf .next
   npm run dev
   ```

2. **Verify dependencies**:
   ```bash
   npm install
   ```

3. **Check import paths**: Ensure all imports use the @ alias for files in src/