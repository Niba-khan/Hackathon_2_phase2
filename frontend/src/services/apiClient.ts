'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { TodoTaskCreate, TodoTaskRead, TodoTaskUpdate } from '../types/todo';

// Base API URL from environment
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api/v1';

// Create a base API client with JWT token handling and request timeout capabilities
class ApiClient {
  private baseUrl: string;
  private token: string | null;

  constructor() {
    this.baseUrl = API_BASE_URL;
    this.token = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;
  }

  // Set the authentication token
  setToken(token: string | null) {
    this.token = token;
    if (typeof window !== 'undefined') {
      if (token) {
        localStorage.setItem('access_token', token);
      } else {
        localStorage.removeItem('access_token');
      }
    }
  }

  // Get the current token
  getToken(): string | null {
    if (typeof window !== 'undefined') {
      // Update token from localStorage if available
      const storedToken = localStorage.getItem('access_token');
      if (storedToken) {
        this.token = storedToken;
      }
    }
    return this.token;
  }

  // Make an API request with proper headers and error handling
  async request<T = any>(endpoint: string, options: RequestInit = {}, timeout: number = 10000): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;

    const headers = {
      'Content-Type': 'application/json',
      ...(this.token && { 'Authorization': `Bearer ${this.token}` }),
      ...options.headers,
    } as Record<string, string>;

    // Create an AbortController for timeout handling
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), timeout);

    try {
      const response = await fetch(url,{
        ...options,
        headers,
        signal: controller.signal, // Pass the abort signal to fetch
      });

      // Clear the timeout if the request completes successfully
      clearTimeout(timeoutId);

      // If the response is 401 (Unauthorized), clear the token and redirect to login
      if (response.status === 401) {
        this.setToken(null);
        if (typeof window !== 'undefined') {
          window.location.href = '/login'; // Redirect to login page
        }
        throw new Error('Session expired. Please log in again.');
      }

      // Attempt to parse the response as JSON
      const contentType = response.headers.get('content-type');
      let data: any = null;

      if (contentType && contentType.includes('application/json')) {
        data = await response.json();
      } else {
        // If not JSON, get text response
        data = await response.text();
      }

      if (!response.ok) {
        // Handle different error statuses with specific messages
        let errorMessage = `Request failed: ${response.status} ${response.statusText}`;

        if (data && typeof data === 'object') {
          // Try to extract meaningful error message from various possible fields
          errorMessage = data?.detail ||
                         data?.message ||
                         data?.error ||
                         (Array.isArray(data) ? data.join(', ') :
                          JSON.stringify(data)); // Convert object to string as fallback
        } else if (typeof data === 'string') {
          // If data is a string, use it as the error message
          errorMessage = data;
        }

        // Log the error for debugging purposes
        console.error(`API Error ${response.status}:`, {
          url,
          status: response.status,
          statusText: response.statusText,
          error: errorMessage,
          responseHeaders: Object.fromEntries(response.headers.entries()),
        });

        throw new Error(errorMessage);
      }

      return data as T;
    } catch (error: any) {
      // Clear the timeout in case of error
      clearTimeout(timeoutId);

      // Handle timeout specifically
      if (error.name === 'AbortError') {
        const timeoutErrorMsg = `Request timeout after ${timeout}ms for ${url}`;
        console.error(timeoutErrorMsg, { url, timeout });
        throw new Error(timeoutErrorMsg);
      }

      console.error(`API request error for ${url}:`, error);

      // Check if it's a network error (TypeError without a status code)
      if (error instanceof TypeError) {
        // This usually means network error or CORS issue
        const networkErrorMsg = `Network error. Please check that the backend server is running and accessible at ${this.baseUrl}.`;
        console.error(networkErrorMsg, { url, baseUrl: this.baseUrl });
        throw new Error(networkErrorMsg);
      }

      // Re-throw the original error
      throw error;
    }
  }

  // Authentication methods
  async register(userData: { email: string; password: string }, timeout?: number) {
    try {
      // First, register the user
      const registrationResponse = await this.request('/auth/register', {
        method: 'POST',
        body: JSON.stringify(userData),
      }, timeout);

      // After successful registration, automatically log the user in
      const loginResponse = await this.login({ email: userData.email, password: userData.password }, timeout);

      // Combine the responses to return user data and token
      return {
        ...registrationResponse,
        access_token: loginResponse.access_token,
        token_type: loginResponse.token_type,
        user_id: loginResponse.user_id,
        email: loginResponse.email
      };
    } catch (error: any) {
      // Re-throw the error to be handled by the calling function
      throw error;
    }
  }

  async login(credentials: { email: string; password: string }, timeout?: number) {
    // The backend expects email and password as query parameters
    const params = new URLSearchParams({
      email: credentials.email,
      password: credentials.password
    });

    const response = await this.request(`/auth/login?${params}`, {
      method: 'POST',
    }, timeout);

    // Store the token if login is successful
    if (response.access_token) {
      this.setToken(response.access_token);
    }

    return response;
  }

  async logout(timeout?: number) {
    // Call the logout endpoint to invalidate the session on the backend
    try {
      await this.request('/auth/logout', {
        method: 'POST',
      }, timeout);
    } catch (error) {
      // Even if the backend logout fails, we should clear the local token
      console.warn('Logout endpoint failed, clearing local token anyway:', error);
    }

    // Clear the token from the client
    this.setToken(null);
  }

  async getProfile(timeout?: number) {
    return await this.request('/auth/me', {}, timeout);
  }

  // Todo methods
  async getTodos(filters?: { limit?: number; offset?: number; status?: string }, timeout?: number): Promise<TodoTaskRead[]> {
    const params = new URLSearchParams();
    if (filters?.limit) params.append('limit', filters.limit.toString());
    if (filters?.offset) params.append('offset', filters.offset.toString());

    // Only append status filter if it's explicitly provided (not just truthy)
    if (filters && 'status' in filters && filters.status !== undefined && filters.status !== null) {
      params.append('status_filter', filters.status);
    }

    const queryString = params.toString();
    const endpoint = queryString ? `/todos?${queryString}` : '/todos';

    return await this.request(endpoint, {}, timeout);
  }

  async createTodo(todoData: TodoTaskCreate, timeout?: number): Promise<TodoTaskRead> {
    return await this.request('/todos/', {
      method: 'POST',
      body: JSON.stringify(todoData),
    }, timeout);
  }

  async getTodo(todoId: string, timeout?: number): Promise<TodoTaskRead> {
    return await this.request(`/todos/${todoId}`, {}, timeout);
  }

  async updateTodo(todoId: string, todoData: TodoTaskUpdate, timeout?: number): Promise<TodoTaskRead> {
    return await this.request(`/todos/${todoId}`, {
      method: 'PUT',
      body: JSON.stringify(todoData),
    }, timeout);
  }

  async deleteTodo(todoId: string, timeout?: number): Promise<void> {
    return await this.request(`/todos/${todoId}`, {
      method: 'DELETE',
    }, timeout);
  }
}

// Create a singleton instance of the API client
export const apiClient = new ApiClient();

// Export a hook to use the API client in React components
export const useApiClient = () => {
  const [client] = useState(() => new ApiClient());
  return client;
};