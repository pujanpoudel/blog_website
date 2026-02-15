/**
 * Type definitions for User entities
 */

export interface User {
    id: string;
    email: string;
    full_name: string;
    role: string;
    is_active: boolean;
    created_at: string;
    updated_at: string;
    metadata?: Record<string, any>;
}

export interface LoginCredentials {
    email: string;
    password: string;
}

export interface TokenResponse {
    access_token: string;
    refresh_token: string;
    token_type: string;
}
