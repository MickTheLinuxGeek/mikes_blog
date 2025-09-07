// User-related type definitions

export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  is_active: boolean;
  is_staff: boolean;
  is_superuser: boolean;
  date_joined: string;
  last_login: string | null;
  profile: UserProfile;
}

export interface UserProfile {
  id: number;
  user: number;
  bio: string;
  avatar: string | null;
  website: string;
  location: string;
  birth_date: string | null;
  social_links: SocialLinks;
  created_at: string;
  updated_at: string;
}

export interface SocialLinks {
  twitter?: string;
  linkedin?: string;
  github?: string;
  facebook?: string;
  instagram?: string;
}

export interface UserRegistrationData {
  username: string;
  email: string;
  password: string;
  password_confirm: string;
  first_name: string;
  last_name: string;
}

export interface UserLoginData {
  username: string;
  password: string;
  remember_me?: boolean;
}

export interface UserUpdateData {
  first_name?: string;
  last_name?: string;
  email?: string;
  profile?: Partial<UserProfileUpdateData>;
}

export interface UserProfileUpdateData {
  bio?: string;
  website?: string;
  location?: string;
  birth_date?: string;
  social_links?: Partial<SocialLinks>;
}

export interface PasswordChangeData {
  old_password: string;
  new_password: string;
  new_password_confirm: string;
}

export interface PasswordResetData {
  email: string;
}

export interface PasswordResetConfirmData {
  token: string;
  new_password: string;
  new_password_confirm: string;
}

export type UserRole = 'admin' | 'author' | 'reader';

export interface UserPermissions {
  can_create_posts: boolean;
  can_edit_posts: boolean;
  can_delete_posts: boolean;
  can_moderate_comments: boolean;
  can_manage_users: boolean;
}