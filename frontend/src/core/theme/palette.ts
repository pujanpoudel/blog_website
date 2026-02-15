/**
 * Color palette tokens - Single Source of Truth
 */

export const palette = {
    // Primary colors - Modern blue-purple gradient
    primary: {
        main: 'hsl(250, 65%, 55%)',
        light: 'hsl(250, 65%, 65%)',
        dark: 'hsl(250, 65%, 45%)',
        contrastText: '#ffffff',
    },

    // Secondary colors - Vibrant accent
    secondary: {
        main: 'hsl(280, 70%, 60%)',
        light: 'hsl(280, 70%, 70%)',
        dark: 'hsl(280, 70%, 50%)',
        contrastText: '#ffffff',
    },

    // Success
    success: {
        main: 'hsl(145, 65%, 45%)',
        light: 'hsl(145, 65%, 55%)',
        dark: 'hsl(145, 65%, 35%)',
        contrastText: '#ffffff',
    },

    // Warning
    warning: {
        main: 'hsl(35, 90%, 55%)',
        light: 'hsl(35, 90%, 65%)',
        dark: 'hsl(35, 90%, 45%)',
        contrastText: '#000000',
    },

    // Error
    error: {
        main: 'hsl(350, 75%, 55%)',
        light: 'hsl(350, 75%, 65%)',
        dark: 'hsl(350, 75%, 45%)',
        contrastText: '#ffffff',
    },

    // Info
    info: {
        main: 'hsl(200, 80%, 50%)',
        light: 'hsl(200, 80%, 60%)',
        dark: 'hsl(200, 80%, 40%)',
        contrastText: '#ffffff',
    },

    // Grays
    grey: {
        50: '#fafafa',
        100: '#f5f5f5',
        200: '#eeeeee',
        300: '#e0e0e0',
        400: '#bdbdbd',
        500: '#9e9e9e',
        600: '#757575',
        700: '#616161',
        800: '#424242',
        900: '#212121',
    },

    // Backgrounds
    background: {
        default: '#fafbfc',
        paper: '#ffffff',
        elevated: '#ffffff',
    },

    // Text
    text: {
        primary: 'rgba(0, 0, 0, 0.87)',
        secondary: 'rgba(0, 0, 0, 0.60)',
        disabled: 'rgba(0, 0, 0, 0.38)',
    },

    // Divider
    divider: 'rgba(0, 0, 0, 0.12)',

    // Common
    common: {
        black: '#000000',
        white: '#ffffff',
    },
} as const;

export type Palette = typeof palette;
