'use client';

import React, { createContext, useContext, useReducer, useEffect } from 'react';
import { UserRead } from '@/types/user';
import { apiClient } from '@/services/apiClient';

interface AuthState {
  user: UserRead | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

interface AuthAction {
  type: string;
  payload?: any;
}

interface AuthContextType {
  state: AuthState;
  login: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
}

const initialState: AuthState = {
  user: null,
  token: null,
  isAuthenticated: false,
  isLoading: true,
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

const authReducer = (state: AuthState, action: AuthAction): AuthState => {
  switch (action.type) {
    case 'LOGIN_START':
      return {
        ...state,
        isLoading: true,
      };
    case 'LOGIN_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        isLoading: false,
      };
    case 'LOGIN_FAILURE':
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
      };
    case 'REGISTER_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        isLoading: false,
      };
    case 'LOGOUT':
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
      };
    case 'SET_USER':
      return {
        ...state,
        user: action.payload.user,
        isAuthenticated: !!action.payload.user,
        isLoading: false,
      };
    default:
      return state;
  }
};

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, dispatch] = useReducer(authReducer, initialState);

  useEffect(() => {
    // Check if user is already logged in on initial load
    const token = localStorage.getItem('access_token');
    const userData = localStorage.getItem('user_data');
    
    if (token && userData) {
      try {
        const user = JSON.parse(userData);
        dispatch({
          type: 'SET_USER',
          payload: { user },
        });
      } catch (error) {
        console.error('Error parsing user data from localStorage:', error);
        // Clear invalid data
        localStorage.removeItem('access_token');
        localStorage.removeItem('user_data');
        dispatch({ type: 'LOGIN_FAILURE' });
      }
    } else {
      dispatch({ type: 'SET_USER', payload: { user: null } });
    }
  }, []);

  const login = async (email: string, password: string) => {
    dispatch({ type: 'LOGIN_START' });

    try {
      // Use the apiClient for login
      const data = await apiClient.login({ email, password });

      // Save token and user data to localStorage
      localStorage.setItem('access_token', data.access_token);
      localStorage.setItem('user_data', JSON.stringify({
        id: data.user_id,
        email: data.email
      }));

      dispatch({
        type: 'LOGIN_SUCCESS',
        payload: {
          user: {
            id: data.user_id,
            email: data.email,
            is_active: true,
            email_verified: false,
            created_at: '',
            updated_at: ''
          },
          token: data.access_token,
        },
      });
    } catch (error: any) {
      dispatch({ type: 'LOGIN_FAILURE' });
      throw error;
    }
  };

  const register = async (email: string, password: string) => {
    try {
      // Use the apiClient for registration
      const data = await apiClient.register({ email, password });

      // Save token and user data to localStorage
      localStorage.setItem('access_token', data.access_token);
      localStorage.setItem('user_data', JSON.stringify({
        id: data.user_id,
        email: data.email
      }));

      dispatch({
        type: 'REGISTER_SUCCESS',
        payload: {
          user: {
            id: data.user_id,
            email: data.email,
            is_active: true,
            email_verified: false,
            created_at: '',
            updated_at: ''
          },
          token: data.access_token,
        },
      });

      return data;
    } catch (error: any) {
      // Ensure the error is properly formatted before throwing
      if (error instanceof Error) {
        throw error;
      } else if (typeof error === 'string') {
        throw new Error(error);
      } else {
        throw new Error('Registration failed');
      }
    }
  };

  const logout = async () => {
    try {
      // Call the logout API to invalidate the session on the backend
      await apiClient.logout();
    } catch (error) {
      console.warn('Logout API call failed, proceeding with local logout:', error);
      // Even if the API call fails, we should still clear the local token
    } finally {
      // Remove token and user data from localStorage
      localStorage.removeItem('access_token');
      localStorage.removeItem('user_data');

      dispatch({ type: 'LOGOUT' });
    }
  };

  const value = {
    state,
    login,
    logout,
    register,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};