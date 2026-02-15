/**
 * Material UI theme configuration
 * Single Source of Truth for all theme values
 */

import { createTheme, ThemeOptions } from '@mui/material/styles';
import { palette } from './palette';
import { typography } from './typography';
import { spacing } from './spacing';

const themeOptions: ThemeOptions = {
    palette: palette as any,
    typography: typography as any,

    spacing: spacing.unit,

    shape: {
        borderRadius: spacing.borderRadius.md,
    },

    components: {
        MuiCssBaseline: {
            styleOverrides: {
                body: {
                    backgroundColor: palette.background.default,
                    fontFamily: typography.fontFamily,
                },
                '*': {
                    boxSizing: 'border-box',
                },
                'html, body, #root': {
                    height: '100%',
                    margin: 0,
                    padding: 0,
                },
            },
        },

        MuiButton: {
            styleOverrides: {
                root: {
                    textTransform: 'none',
                    fontWeight: typography.fontWeightMedium,
                    borderRadius: spacing.borderRadius.md,
                    padding: `${spacing.sm}px ${spacing.md}px`,
                    boxShadow: 'none',
                    '&:hover': {
                        boxShadow: spacing.shadows.sm,
                    },
                },
                contained: {
                    '&:hover': {
                        boxShadow: spacing.shadows.md,
                    },
                },
            },
        },

        MuiCard: {
            styleOverrides: {
                root: {
                    borderRadius: spacing.borderRadius.lg,
                    boxShadow: spacing.shadows.sm,
                    '&:hover': {
                        boxShadow: spacing.shadows.md,
                    },
                    transition: 'box-shadow 0.3s ease-in-out',
                },
            },
        },

        MuiTextField: {
            styleOverrides: {
                root: {
                    '& .MuiOutlinedInput-root': {
                        borderRadius: spacing.borderRadius.md,
                    },
                },
            },
        },

        MuiPaper: {
            styleOverrides: {
                root: {
                    borderRadius: spacing.borderRadius.md,
                },
                elevation1: {
                    boxShadow: spacing.shadows.sm,
                },
                elevation2: {
                    boxShadow: spacing.shadows.md,
                },
                elevation3: {
                    boxShadow: spacing.shadows.lg,
                },
            },
        },

        MuiAppBar: {
            styleOverrides: {
                root: {
                    boxShadow: spacing.shadows.sm,
                },
            },
        },

        MuiDrawer: {
            styleOverrides: {
                paper: {
                    borderRight: `1px solid ${palette.divider}`,
                    boxShadow: 'none',
                },
            },
        },
    },
};

export const theme = createTheme(themeOptions);

export default theme;
