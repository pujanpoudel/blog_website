/**
 * Type definitions for API responses
 */

export interface APIError {
    detail: string;
    status_code?: number;
}

export interface SuccessResponse<T = any> {
    data: T;
    message?: string;
}
