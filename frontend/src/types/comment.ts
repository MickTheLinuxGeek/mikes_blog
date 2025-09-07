// Comment-related type definitions

import { User } from './user';

export interface Comment {
  id: number;
  content: string;
  author: User;
  post: number;
  parent: number | null;
  replies: Comment[];
  is_approved: boolean;
  is_flagged: boolean;
  created_at: string;
  updated_at: string;
}

export interface CommentSummary {
  id: number;
  content: string;
  author: {
    id: number;
    username: string;
    first_name: string;
    last_name: string;
    profile: {
      avatar: string | null;
    };
  };
  post: number;
  parent: number | null;
  reply_count: number;
  is_approved: boolean;
  is_flagged: boolean;
  created_at: string;
  updated_at: string;
}

export interface CommentCreateData {
  content: string;
  post: number;
  parent?: number | null;
}

export interface CommentUpdateData {
  id: number;
  content: string;
}

export interface CommentFilters {
  post?: number;
  author?: number;
  is_approved?: boolean;
  is_flagged?: boolean;
  search?: string;
  ordering?: string;
}

export interface CommentsState {
  comments: CommentSummary[];
  isLoading: boolean;
  error: string | null;
  pagination: {
    count: number;
    next: string | null;
    previous: string | null;
    current_page: number;
    total_pages: number;
  };
  filters: CommentFilters;
}

export interface CommentFormData {
  content: string;
  parent?: number | null;
}

export interface CommentModerationData {
  id: number;
  is_approved: boolean;
  is_flagged: boolean;
  moderation_reason?: string;
}

export interface CommentStats {
  total_comments: number;
  approved_comments: number;
  pending_comments: number;
  flagged_comments: number;
  recent_comments: CommentSummary[];
}

export type CommentAction =
  | { type: 'FETCH_COMMENTS_START' }
  | { type: 'FETCH_COMMENTS_SUCCESS'; payload: { comments: CommentSummary[]; pagination: any } }
  | { type: 'FETCH_COMMENTS_FAILURE'; payload: string }
  | { type: 'ADD_COMMENT_SUCCESS'; payload: CommentSummary }
  | { type: 'UPDATE_COMMENT_SUCCESS'; payload: CommentSummary }
  | { type: 'DELETE_COMMENT_SUCCESS'; payload: number }
  | { type: 'SET_FILTERS'; payload: CommentFilters }
  | { type: 'CLEAR_ERROR' };