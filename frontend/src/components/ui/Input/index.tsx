/**
 * Input component - Single Source of Truth for all text inputs
 * Wraps Material UI TextField with consistent styling
 */

import React from 'react';
import { TextField, TextFieldProps } from '@mui/material';

export interface InputProps extends Omit<TextFieldProps, 'variant'> {
    variant?: 'outlined' | 'filled' | 'standard';
}

export const Input: React.FC<InputProps> = ({ variant = 'outlined', ...props }) => {
    return <TextField variant={variant} fullWidth {...props} />;
};

export default Input;
