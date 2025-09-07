// Blog post-related type definitions

import { User } from './user';

export interface BlogPost {
  id: number;
  title: string;
  slug: string;
  content: string;
  excerpt: string;
  author: User;
  status: PostStatus;
  featured_image: string | null;
  categories: Category[];
  tags: Tag[];
  view_count: number;
  reading_time: number;
  is_featured: boolean;
  allow_comments: boolean;
  meta_title: string;
  meta_description: string;
  created_at: string;
  updated_at: string;
  published_at: string | null;
}

export interface BlogPostSummary {
  id: number;
  title: string;
  slug: string;
  excerpt: string;
  author: {
    id: number;
    username: string;
    first_name: string;
    last_name: string;
  };
  featured_image: string | null;
  categories: Category[];
  tags: Tag[];
  view_count: number;
  reading_time: number;
  is_featured: boolean;
  created_at: string;
  published_at: string | null;
}

export interface Category {
  id: number;
  name: string;
  slug: string;
  description: string;
  parent: number | null;
  post_count: number;
  created_at: string;
}

export interface Tag {
  id: number;
  name: string;
  slug: string;
  post_count: number;
  created_at: string;
}

export type PostStatus = 'draft' | 'published' | 'archived';

export interface BlogPostCreateData {
  title: string;
  content: string;
  excerpt?: string;
  status: PostStatus;
  featured_image?: File | null;
  categories: number[];
  tags: string[];
  is_featured?: boolean;
  allow_comments?: boolean;
  meta_title?: string;
  meta_description?: string;
}

export interface BlogPostUpdateData extends Partial<BlogPostCreateData> {
  id: number;
}

export interface BlogPostFilters {
  search?: string;
  category?: number;
  tag?: number;
  author?: number;
  status?: PostStatus;
  is_featured?: boolean;
  date_from?: string;
  date_to?: string;
  ordering?: string;
}

export interface BlogPostsState {
  posts: BlogPostSummary[];
  currentPost: BlogPost | null;
  categories: Category[];
  tags: Tag[];
  isLoading: boolean;
  error: string | null;
  pagination: {
    count: number;
    next: string | null;
    previous: string | null;
    current_page: number;
    total_pages: number;
  };
  filters: BlogPostFilters;
}

export interface PostEditorState {
  title: string;
  content: string;
  excerpt: string;
  status: PostStatus;
  categories: number[];
  tags: string[];
  featured_image: File | null;
  is_featured: boolean;
  allow_comments: boolean;
  meta_title: string;
  meta_description: string;
  isDirty: boolean;
  isAutoSaving: boolean;
  lastSaved: string | null;
}

export interface PostStats {
  total_posts: number;
  published_posts: number;
  draft_posts: number;
  total_views: number;
  total_comments: number;
  popular_posts: BlogPostSummary[];
  recent_posts: BlogPostSummary[];
}