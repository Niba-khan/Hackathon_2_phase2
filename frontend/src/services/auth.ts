// Frontend authentication utilities
import { jwtDecode } from 'jwt-decode';

// Store JWT token in localStorage
export const setToken = (token: string) => {
  localStorage.setItem('access_token', token);
};

export const getToken = (): string | null => {
  return localStorage.getItem('access_token');
};

export const removeToken = () => {
  localStorage.removeItem('access_token');
};

export const isAuthenticated = (): boolean => {
  const token = getToken();
  if (!token) return false;

  try {
    const decoded: any = jwtDecode(token);
    const currentTime = Date.now() / 1000;
    return decoded.exp > currentTime;
  } catch (error) {
    return false;
  }
};

export interface UserInfo {
  sub: string;
  name?: string;
  email?: string;
  iat?: number;
  exp?: number;
}

export const getCurrentUserId = (): string | null => {
  const token = getToken();
  if (!token) return null;

  try {
    const decoded: any = jwtDecode(token);
    return decoded.sub;
  } catch (error) {
    return null;
  }
};

export const getUserInfo = (): UserInfo => {
  const token = getToken();
  if (!token) return { sub: '', name: '', email: '' };

  try {
    const decoded: UserInfo = jwtDecode(token);
    return decoded;
  } catch (error) {
    return { sub: '', name: '', email: '' };
  }
};