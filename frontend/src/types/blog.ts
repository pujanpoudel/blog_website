/**
 * Type definitions for Blog entities
 */

export interface Blog {
    id: string;
    title: string;
    slug: string;
    content: string;
    excerpt?: string;
    featured_image_url?: string;
    video_url?: string;
    status: 'draft' | 'published' | 'archived';
    author_id?: string;
    published_at?: string;
    created_at: string;
    updated_at: string;
    metadata?: Record<string, any>;
}

export interface BlogCreate {
    title: string;
    content: string;
    excerpt?: string;
    featured_image_url?: string;
    video_url?: string;
}

export interface BlogUpdate {
    title?: string;
    content?: string;
    excerpt?: string;
    featured_image_url?: string;
    video_url?: string;
}

export interface BlogListResponse {
    total: number;
    offset: number;
    limit: number;
    items: Blog[];
}

export interface BlogFilters {
    status?: string;
    search?: string;
    offset?: number;
    limit?: number;
}
