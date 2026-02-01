// frontend/src/types/user.ts

export interface UserBase {
  email: string;
  is_active: boolean;
  email_verified: boolean;
}

export interface UserRead extends UserBase {
  id: string;
  created_at: string;
  updated_at: string;
}

export interface UserCreate extends UserBase {
  password: string;
}

export interface UserUpdate {
  email?: string;
  is_active?: boolean;
  email_verified?: boolean;
  password?: string;
}