/**
 * UI state management with Zustand
 * Single Source of Truth for UI-related state (modals, toasts, loading)
 */

import { create } from 'zustand';

interface ToastState {
    open: boolean;
    message: string;
    severity: 'success' | 'error' | 'warning' | 'info';
}

interface ModalState {
    isOpen: boolean;
    title: string;
    content: React.ReactNode | null;
}

interface ConfirmDialogState {
    isOpen: boolean;
    title: string;
    message: string;
    onConfirm: (() => void) | null;
}

interface UIState {
    toast: ToastState;
    modal: ModalState;
    confirmDialog: ConfirmDialogState;
    globalLoading: boolean;

    // Toast actions
    showToast: (message: string, severity?: ToastState['severity']) => void;
    hideToast: () => void;

    // Modal actions
    openModal: (title: string, content: React.ReactNode) => void;
    closeModal: () => void;

    // Confirm dialog actions
    openConfirmDialog: (title: string, message: string, onConfirm: () => void) => void;
    closeConfirmDialog: () => void;

    // Global loading
    setGlobalLoading: (loading: boolean) => void;
}

export const useUIStore = create<UIState>((set) => ({
    toast: {
        open: false,
        message: '',
        severity: 'info',
    },
    modal: {
        isOpen: false,
        title: '',
        content: null,
    },
    confirmDialog: {
        isOpen: false,
        title: '',
        message: '',
        onConfirm: null,
    },
    globalLoading: false,

    showToast: (message, severity = 'info') => set({
        toast: { open: true, message, severity },
    }),

    hideToast: () => set((state) => ({
        toast: { ...state.toast, open: false },
    })),

    openModal: (title, content) => set({
        modal: { isOpen: true, title, content },
    }),

    closeModal: () => set({
        modal: { isOpen: false, title: '', content: null },
    }),

    openConfirmDialog: (title, message, onConfirm) => set({
        confirmDialog: { isOpen: true, title, message, onConfirm },
    }),

    closeConfirmDialog: () => set({
        confirmDialog: { isOpen: false, title: '', message: '', onConfirm: null },
    }),

    setGlobalLoading: (globalLoading) => set({ globalLoading }),
}));
