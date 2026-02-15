/**
 * Blog status constants - Single Source of Truth
 */

export const BLOG_STATUS = {
    DRAFT: 'draft',
    PUBLISHED: 'published',
    ARCHIVED: 'archived',
} as const;

export type BlogStatus = (typeof BLOG_STATUS)[keyof typeof BLOG_STATUS];

export const BLOG_STATUS_LABELS: Record<BlogStatus, string> = {
    [BLOG_STATUS.DRAFT]: 'Draft',
    [BLOG_STATUS.PUBLISHED]: 'Published',
    [BLOG_STATUS.ARCHIVED]: 'Archived',
};

export const BLOG_STATUS_COLORS: Record<BlogStatus, 'default' | 'success' | 'warning' | 'error' | 'info'> = {
    [BLOG_STATUS.DRAFT]: 'default',
    [BLOG_STATUS.PUBLISHED]: 'success',
    [BLOG_STATUS.ARCHIVED]: 'warning',
};

export default BLOG_STATUS;
