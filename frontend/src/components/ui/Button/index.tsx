/**
 * Button component - Single Source of Truth for all buttons
 * Wraps Material UI Button with consistent styling
 */

import React from 'react';
import { Button as MuiButton, ButtonProps as MuiButtonProps, CircularProgress } from '@mui/material';

export interface ButtonProps extends Omit<MuiButtonProps, 'variant'> {
    variant?: 'contained' | 'outlined' | 'text';
    loading?: boolean;
    fullWidth?: boolean;
}

export const Button: React.FC<ButtonProps> = ({
    children,
    loading = false,
    disabled,
    fullWidth = false,
    variant = 'contained',
    ...props
}) => {
    return (
        <MuiButton
            variant={variant}
            disabled={disabled || loading}
            fullWidth={fullWidth}
            {...props}
        >
            {loading ? <CircularProgress size={20} color="inherit" /> : children}
        </MuiButton>
    );
};

export default Button;
