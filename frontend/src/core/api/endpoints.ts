/**
 * Type-safe API endpoint functions
 * All API calls go through this module
 */

import apiClient from './client';
import API_ROUTES from '../constants/api';
import type { LoginCredentials, TokenResponse, User } from '../../types/user';
import type { Blog, BlogCreate, BlogUpdate, BlogListResponse, BlogFilters } from '../../types/blog';

/**
 * Auth API endpoints
 */
export const authAPI = {
    login: async (credentials: LoginCredentials): Promise<TokenResponse> => {
        const response = await apiClient.post(API_ROUTES.AUTH.LOGIN, credentials);
        return response.data;
    },

    logout: async (): Promise<void> => {
        await apiClient.post(API_ROUTES.AUTH.LOGOUT);
    },

    getCurrentUser: async (): Promise<User> => {
        const response = await apiClient.get(API_ROUTES.AUTH.ME);
        return response.data;
    },

    refreshToken: async (refreshToken: string): Promise<{ access_token: string }> => {
        const response = await apiClient.post(API_ROUTES.AUTH.REFRESH, { refresh_token: refreshToken });
        return response.data;
    },
};

/**
 * Blog API endpoints
 */
export const blogAPI = {
    list: async (filters?: BlogFilters): Promise<BlogListResponse> => {
        const params = new URLSearchParams();

        if (filters?.status) params.append('status', filters.status);
        if (filters?.search) params.append('search', filters.search);
        if (filters?.offset !== undefined) params.append('offset', filters.offset.toString());
        if (filters?.limit !== undefined) params.append('limit', filters.limit.toString());

        const response = await apiClient.get(`${API_ROUTES.BLOGS.LIST}?${params.toString()}`);
        return response.data;
    },

    create: async (data: BlogCreate): Promise<Blog> => {
        const response = await apiClient.post(API_ROUTES.BLOGS.CREATE, data);
        return response.data;
    },

    get: async (id: string): Promise<Blog> => {
        const response = await apiClient.get(API_ROUTES.BLOGS.GET(id));
        return response.data;
    },

    update: async (id: string, data: BlogUpdate): Promise<Blog> => {
        const response = await apiClient.put(API_ROUTES.BLOGS.UPDATE(id), data);
        return response.data;
    },

    delete: async (id: string): Promise<void> => {
        await apiClient.delete(API_ROUTES.BLOGS.DELETE(id));
    },

    publish: async (id: string): Promise<Blog> => {
        const response = await apiClient.post(API_ROUTES.BLOGS.PUBLISH(id));
        return response.data;
    },

    unpublish: async (id: string): Promise<Blog> => {
        const response = await apiClient.post(API_ROUTES.BLOGS.UNPUBLISH(id));
        return response.data;
    },
};

/**
 * Media API endpoints
 */
export const mediaAPI = {
    uploadImage: async (file: File, blogId?: string): Promise<{ url: string }> => {
        const formData = new FormData();
        formData.append('file', file);
        if (blogId) formData.append('blog_id', blogId);
        formData.append('image_type', 'content');

        const response = await apiClient.post(API_ROUTES.MEDIA.UPLOAD, formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        });
        return response.data;
    },

    deleteImage: async (imageUrl: string): Promise<void> => {
        await apiClient.delete(API_ROUTES.MEDIA.DELETE, { data: { image_url: imageUrl } });
    },
};
