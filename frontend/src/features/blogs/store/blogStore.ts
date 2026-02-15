/**
 * Blog state management with Zustand
 * Single Source of Truth for blog data
 */

import { create } from 'zustand';
import type { Blog, BlogFilters } from '../../../types/blog';

interface BlogState {
    blogs: Blog[];
    currentBlog: Blog | null;
    total: number;
    filters: BlogFilters;
    isLoading: boolean;
    error: string | null;

    // Actions
    setBlogs: (blogs: Blog[], total: number) => void;
    setCurrentBlog: (blog: Blog | null) => void;
    addBlog: (blog: Blog) => void;
    updateBlog: (id: string, updates: Partial<Blog>) => void;
    removeBlog: (id: string) => void;
    setFilters: (filters: BlogFilters) => void;
    setLoading: (loading: boolean) => void;
    setError: (error: string | null) => void;
    clearBlogs: () => void;
}

export const useBlogStore = create<BlogState>((set) => ({
    blogs: [],
    currentBlog: null,
    total: 0,
    filters: {
        offset: 0,
        limit: 20,
    },
    isLoading: false,
    error: null,

    setBlogs: (blogs, total) => set({ blogs, total, error: null }),

    setCurrentBlog: (blog) => set({ currentBlog: blog }),

    addBlog: (blog) => set((state) => ({
        blogs: [blog, ...state.blogs],
        total: state.total + 1,
    })),

    updateBlog: (id, updates) => set((state) => ({
        blogs: state.blogs.map((blog) =>
            blog.id === id ? { ...blog, ...updates } : blog
        ),
        currentBlog: state.currentBlog?.id === id
            ? { ...state.currentBlog, ...updates }
            : state.currentBlog,
    })),

    removeBlog: (id) => set((state) => ({
        blogs: state.blogs.filter((blog) => blog.id !== id),
        total: state.total - 1,
        currentBlog: state.currentBlog?.id === id ? null : state.currentBlog,
    })),

    setFilters: (filters) => set({ filters }),

    setLoading: (isLoading) => set({ isLoading }),

    setError: (error) => set({ error }),

    clearBlogs: () => set({ blogs: [], total: 0, currentBlog: null }),
}));
