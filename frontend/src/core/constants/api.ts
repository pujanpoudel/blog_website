/**
 * API route constants - Single Source of Truth
 */

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

export const API_ROUTES = {
    // Base
    BASE: API_BASE_URL,

    // Auth endpoints
    AUTH: {
        LOGIN: `${API_BASE_URL}/api/v1/auth/login`,
        REFRESH: `${API_BASE_URL}/api/v1/auth/refresh`,
        LOGOUT: `${API_BASE_URL}/api/v1/auth/logout`,
        ME: `${API_BASE_URL}/api/v1/auth/me`,
    },

    // Blog endpoints
    BLOGS: {
        LIST: `${API_BASE_URL}/api/v1/blogs`,
        CREATE: `${API_BASE_URL}/api/v1/blogs`,
        GET: (id: string) => `${API_BASE_URL}/api/v1/blogs/${id}`,
        UPDATE: (id: string) => `${API_BASE_URL}/api/v1/blogs/${id}`,
        DELETE: (id: string) => `${API_BASE_URL}/api/v1/blogs/${id}`,
        PUBLISH: (id: string) => `${API_BASE_URL}/api/v1/blogs/${id}/publish`,
        UNPUBLISH: (id: string) => `${API_BASE_URL}/api/v1/blogs/${id}/unpublish`,
    },

    // Media endpoints
    MEDIA: {
        UPLOAD: `${API_BASE_URL}/api/v1/media/upload`,
        DELETE: `${API_BASE_URL}/api/v1/media/delete`,
    },
} as const;

export default API_ROUTES;
