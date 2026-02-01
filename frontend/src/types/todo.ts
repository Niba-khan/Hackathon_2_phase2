// frontend/src/types/todo.ts

export interface TodoTaskBase {
  title: string;
  description?: string;
  is_completed: boolean;
}

export interface TodoTaskRead extends TodoTaskBase {
  id: string;
  created_at: string;
  updated_at: string;
  owner_user_id: string;
}

export interface TodoTaskCreate extends TodoTaskBase {}

export interface TodoTaskUpdate {
  title?: string;
  description?: string;
  is_completed?: boolean;
}