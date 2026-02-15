/**
 * Navigation configuration - Enforces 3-click rule
 * Single Source of Truth for application navigation
 */

import {
    Dashboard as DashboardIcon,
    Article as ArticleIcon,
    Settings as SettingsIcon,
    Add as AddIcon,
    List as ListIcon,
} from '@mui/icons-material';

export interface NavItem {
    id: string;
    label: string;
    path: string;
    icon: any;
    children?: NavItem[];
}

/**
 * Main navigation structure
 * Designed to enforce 3-click rule:
 * - Level 1: Sidebar items (1 click from anywhere)
 * - Level 2: Sub-items (2 clicks from root)
 * - Level 3: Actions within pages (3 clicks from root)
 */
export const NAVIGATION: NavItem[] = [
    {
        id: 'dashboard',
        label: 'Dashboard',
        path: '/dashboard',
        icon: DashboardIcon,
    },
    {
        id: 'blogs',
        label: 'Blogs',
        path: '/blogs',
        icon: ArticleIcon,
        children: [
            {
                id: 'blogs-all',
                label: 'All Blogs',
                path: '/blogs',
                icon: ListIcon,
            },
            {
                id: 'blogs-create',
                label: 'Create New',
                path: '/blogs/new',
                icon: AddIcon,
            },
        ],
    },
    {
        id: 'settings',
        label: 'Settings',
        path: '/settings',
        icon: SettingsIcon,
    },
];

/**
 * Breadcrumb configuration for each route
 */
export const BREADCRUMBS: Record<string, { label: string; path?: string }[]> = {
    '/dashboard': [{ label: 'Dashboard' }],
    '/blogs': [{ label: 'Blogs' }],
    '/blogs/new': [
        { label: 'Blogs', path: '/blogs' },
        { label: 'Create New' },
    ],
    '/blogs/:id': [
        { label: 'Blogs', path: '/blogs' },
        { label: 'Edit' },
    ],
    '/settings': [{ label: 'Settings' }],
};

export default NAVIGATION;
