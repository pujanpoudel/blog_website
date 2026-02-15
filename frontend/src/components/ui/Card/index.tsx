/**
 * Card component - Single Source of Truth for all cards
 * Wraps Material UI Card with consistent styling
 */

import React from 'react';
import { Card as MuiCard, CardProps as MuiCardProps, CardContent, CardActions } from '@mui/material';
import { Box } from '@mui/material';

export interface CardProps extends MuiCardProps {
    children: React.ReactNode;
    actions?: React.ReactNode;
    noPadding?: boolean;
}

export const Card: React.FC<CardProps> = ({
    children,
    actions,
    noPadding = false,
    ...props
}) => {
    return (
        <MuiCard {...props}>
            {noPadding ? (
                <Box>{children}</Box>
            ) : (
                <CardContent>{children}</CardContent>
            )}
            {actions && <CardActions>{actions}</CardActions>}
        </MuiCard>
    );
};

export default Card;
