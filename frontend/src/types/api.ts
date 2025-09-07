// API-related type definitions

import { AxiosRequestConfig, AxiosResponse } from 'axios';

export interface ApiClient {
  get<T = any>(url: string, config?: AxiosRequestConfig): Promise<T>;
  post<T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T>;
  put<T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T>;
  patch<T = any>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T>;
  delete<T = any>(url: string, config?: AxiosRequestConfig): Promise<T>;
}

export interface ApiEndpoints {
  // Authentication
  login: string;
  logout: string;
  register: string;
  refreshToken: string;
  profile: string;
  
  // Blog Posts
  posts: string;
  postDetail: (slug: string) => string;
  postCreate: string;
  postUpdate: (id: number) => string;
  postDelete: (id: number) => string;
  
  // Categories
  categories: string;
  categoryDetail: (id: number) => string;
  
  // Tags
  tags: string;
  tagDetail: (id: number) => string;
  
  // Comments
  comments: string;
  commentDetail: (id: number) => string;
  commentsByPost: (postId: number) => string;
  
  // Users
  users: string;
  userDetail: (id: number) => string;
  
  // File uploads
  imageUpload: string;
  fileUpload: string;
}

export interface ApiRequestConfig extends AxiosRequestConfig {
  requiresAuth?: boolean;
  retries?: number;
  timeout?: number;
}

export interface ApiErrorResponse {
  message: string;
  errors?: Record<string, string[]>;
  status: number;
  timestamp: string;
}

export interface PaginationParams {
  page?: number;
  page_size?: number;
  ordering?: string;
}

export interface SearchParams {
  search?: string;
  [key: string]: any;
}

export interface ApiQueryParams extends PaginationParams, SearchParams {}

export interface FileUploadResponse {
  id: number;
  url: string;
  filename: string;
  size: number;
  content_type: string;
  created_at: string;
}

export interface ApiServiceConfig {
  baseURL: string;
  timeout: number;
  retries: number;
  retryDelay: number;
}

export type HttpMethod = 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';

export interface ApiRequestOptions {
  method: HttpMethod;
  url: string;
  data?: any;
  params?: any;
  headers?: Record<string, string>;
  requiresAuth?: boolean;
  timeout?: number;
}

export interface ApiCache {
  get<T>(key: string): T | null;
  set<T>(key: string, value: T, ttl?: number): void;
  delete(key: string): void;
  clear(): void;
}

export interface ApiInterceptors {
  request: {
    use: (
      onFulfilled?: (config: any) => any,
      onRejected?: (error: any) => any
    ) => number;
    eject: (id: number) => void;
  };
  response: {
    use: (
      onFulfilled?: (response: AxiosResponse) => AxiosResponse,
      onRejected?: (error: any) => any
    ) => number;
    eject: (id: number) => void;
  };
}