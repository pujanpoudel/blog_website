/**
 * Typography tokens - Single Source of Truth
 */

export const typography = {
    fontFamily: '"Inter", "Roboto", "Helvetica", "Arial", sans-serif',

    // Font sizes
    fontSize: 14,

    // Font weights
    fontWeightLight: 300,
    fontWeightRegular: 400,
    fontWeightMedium: 500,
    fontWeightSemiBold: 600,
    fontWeightBold: 700,

    // Headings
    h1: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 700,
        fontSize: '2.5rem',
        lineHeight: 1.2,
        letterSpacing: '-0.01562em',
    },
    h2: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 700,
        fontSize: '2rem',
        lineHeight: 1.3,
        letterSpacing: '-0.00833em',
    },
    h3: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 600,
        fontSize: '1.75rem',
        lineHeight: 1.4,
        letterSpacing: '0em',
    },
    h4: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 600,
        fontSize: '1.5rem',
        lineHeight: 1.4,
        letterSpacing: '0.00735em',
    },
    h5: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 600,
        fontSize: '1.25rem',
        lineHeight: 1.5,
        letterSpacing: '0em',
    },
    h6: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 600,
        fontSize: '1rem',
        lineHeight: 1.6,
        letterSpacing: '0.0075em',
    },

    // Body text
    body1: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 400,
        fontSize: '1rem',
        lineHeight: 1.5,
        letterSpacing: '0.00938em',
    },
    body2: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 400,
        fontSize: '0.875rem',
        lineHeight: 1.43,
        letterSpacing: '0.01071em',
    },

    // Button
    button: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 500,
        fontSize: '0.875rem',
        lineHeight: 1.75,
        letterSpacing: '0.02857em',
        textTransform: 'none' as const,
    },

    // Caption
    caption: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 400,
        fontSize: '0.75rem',
        lineHeight: 1.66,
        letterSpacing: '0.03333em',
    },

    // Overline
    overline: {
        fontFamily: '"Inter", sans-serif',
        fontWeight: 400,
        fontSize: '0.75rem',
        lineHeight: 2.66,
        letterSpacing: '0.08333em',
        textTransform: 'uppercase' as const,
    },
} as const;

export type Typography = typeof typography;
