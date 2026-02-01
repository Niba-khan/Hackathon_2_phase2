/**
 * Error handling utility for the frontend application
 */

// Define error types
export interface ApiError {
  message: string;
  status: number;
  details?: any;
}

// Handle API errors
export function handleApiError(error: any): ApiError {
  // If it's already an ApiError, return it
  if (error.status && error.message) {
    return error;
  }

  // If it's a fetch/network error
  if (error instanceof TypeError) {
    return {
      message: 'Network error. Please check your connection.',
      status: 0,
      details: error.message
    };
  }

  // If it's an error with response data
  if (error.response) {
    return {
      message: error.response.data?.detail || `API error: ${error.response.status}`,
      status: error.response.status,
      details: error.response.data
    };
  }

  // If it's a generic error
  return {
    message: error.message || 'An unexpected error occurred',
    status: 500,
    details: error
  };
}

// Handle authentication errors specifically
export function handleAuthError(error: any): ApiError {
  const apiError = handleApiError(error);
  
  // If it's a 401 (unauthorized), redirect to login
  if (apiError.status === 401) {
    // Clear any stored tokens
    if (typeof window !== 'undefined') {
      localStorage.removeItem('jwt_token');
    }
    
    // Redirect to login page
    if (typeof window !== 'undefined') {
      window.location.href = '/login';
    }
  }
  
  return apiError;
}

// Log errors to console (in development) or to an error tracking service
export function logError(error: any, context?: string) {
  const errorMessage = context ? `${context}: ${error.message || error}` : error.message || error;
  
  // In development, log to console
  if (process.env.NODE_ENV !== 'production') {
    console.error(errorMessage, error);
  }
  
  // In production, you might send to an error tracking service
  // Example: send to Sentry, LogRocket, etc.
  // if (process.env.NODE_ENV === 'production') {
  //   Sentry.captureException(error, { contexts: { custom: context } });
  // }
}

// Format error messages for display to users
export function formatErrorMessage(apiError: ApiError): string {
  switch (apiError.status) {
    case 400:
      return 'Bad request. Please check your input.';
    case 401:
      return 'Authentication required. Please log in.';
    case 403:
      return 'Access forbidden. You do not have permission to perform this action.';
    case 404:
      return 'Resource not found.';
    case 409:
      return 'Conflict occurred. The resource already exists.';
    case 422:
      return 'Validation error. Please check your input.';
    case 500:
      return 'Server error. Please try again later.';
    default:
      return apiError.message || 'An unexpected error occurred.';
  }
}