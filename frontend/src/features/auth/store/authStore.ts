/**
 * Auth state management with Zustand
 * Single Source of Truth for authentication state
 */

import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import type { User } from '../../../types/user';

interface AuthState {
    user: User | null;
    accessToken: string | null;
    refreshToken: string | null;
    isAuthenticated: boolean;
    isLoading: boolean;
    error: string | null;

    // Actions
    setUser: (user: User | null) => void;
    setTokens: (accessToken: string, refreshToken: string) => void;
    clearTokens: () => void;
    setLoading: (loading: boolean) => void;
    setError: (error: string | null) => void;
    logout: () => void;
}

export const useAuthStore = create<AuthState>()(
    persist(
        (set) => ({
            user: null,
            accessToken: null,
            refreshToken: null,
            isAuthenticated: false,
            isLoading: false,
            error: null,

            setUser: (user) => set({ user, isAuthenticated: !!user }),

            setTokens: (accessToken, refreshToken) => {
                // Store in localStorage for axios interceptor
                localStorage.setItem('access_token', accessToken);
                localStorage.setItem('refresh_token', refreshToken);

                set({
                    accessToken,
                    refreshToken,
                    isAuthenticated: true,
                    error: null,
                });
            },

            clearTokens: () => {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');

                set({
                    accessToken: null,
                    refreshToken: null,
                    isAuthenticated: false,
                });
            },

            setLoading: (isLoading) => set({ isLoading }),

            setError: (error) => set({ error }),

            logout: () => {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');

                set({
                    user: null,
                    accessToken: null,
                    refreshToken: null,
                    isAuthenticated: false,
                    error: null,
                });
            },
        }),
        {
            name: 'auth-storage',
            partialize: (state) => ({
                user: state.user,
                accessToken: state.accessToken,
                refreshToken: state.refreshToken,
            }),
        }
    )
);
