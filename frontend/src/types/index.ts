export interface User {
  id: string;
  email: string;
  username: string;
  created_at: string;
  updated_at: string;
  is_active: boolean;
}

export interface UserCreate {
  email: string;
  username: string;
  password: string;
}

export interface UserLogin {
  email: string;
  password: string;
}

export interface Token {
  access_token: string;
  token_type: string;
}

export interface Item {
  id: string;
  title: string;
  description?: string;
  priority: "low" | "medium" | "high";
  created_by: string;
  created_at: string;
  updated_at: string;
  updated_by?: string;
  completed: boolean;
  completed_at?: string;
}

export interface ItemCreate {
  title: string;
  description?: string;
  priority: "low" | "medium" | "high";
}

export interface ItemUpdate {
  title?: string;
  description?: string;
  priority?: "low" | "medium" | "high";
  completed?: boolean;
}

export interface History {
  id: string;
  action: "create" | "update" | "delete" | "complete" | "uncomplete";
  item_id: string;
  user_id: string;
  details: string;
  created_at: string;
  item_title: string;
  username: string;
}

export interface ApiResponse<T> {
  data: T;
  message?: string;
  error?: string;
}
