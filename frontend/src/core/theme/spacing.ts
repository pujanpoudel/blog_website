/**
 * Spacing system - 8px grid
 * Single Source of Truth for all spacing
 */

const BASE_SPACING = 8;

export const spacing = {
    unit: BASE_SPACING,

    // Common spacing values
    xs: BASE_SPACING * 0.5,   // 4px
    sm: BASE_SPACING,          // 8px
    md: BASE_SPACING * 2,      // 16px
    lg: BASE_SPACING * 3,      // 24px
    xl: BASE_SPACING * 4,      // 32px
    xxl: BASE_SPACING * 6,     // 48px

    // Layout spacing
    sidebarWidth: 280,
    headerHeight: 64,
    contentPadding: BASE_SPACING * 3,  // 24px

    // Border radius
    borderRadius: {
        none: 0,
        sm: 4,
        md: 8,
        lg: 12,
        xl: 16,
        full: 9999,
    },

    // Shadows
    shadows: {
        sm: '0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.08)',
        md: '0 4px 6px rgba(0,0,0,0.1), 0 2px 4px rgba(0,0,0,0.06)',
        lg: '0 10px 15px rgba(0,0,0,0.1), 0 4px 6px rgba(0,0,0,0.05)',
        xl: '0 20px 25px rgba(0,0,0,0.1), 0 10px 10px rgba(0,0,0,0.04)',
    },
} as const;

/**
 * Helper function to get spacing value
 * @param multiplier - Multiplier for base spacing unit
 * @returns Spacing value in pixels
 */
export const getSpacing = (multiplier: number): number => {
    return BASE_SPACING * multiplier;
};

export type Spacing = typeof spacing;
