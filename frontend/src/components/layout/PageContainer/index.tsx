/**
 * PageContainer - Layout wrapper for all pages
 * Single Source of Truth for consistent page layout
 */

import React from 'react';
import { Box, Container, Typography } from '@mui/material';
import { spacing } from '../../../core/theme/spacing';

export interface PageContainerProps {
    children: React.ReactNode;
    title?: string;
    subtitle?: string;
    maxWidth?: 'xs' | 'sm' | 'md' | 'lg' | 'xl' | false;
    actions?: React.ReactNode;
}

export const PageContainer: React.FC<PageContainerProps> = ({
    children,
    title,
    subtitle,
    maxWidth = 'lg',
    actions,
}) => {
    return (
        <Container maxWidth={maxWidth} sx={{ py: spacing.lg }}>
            {(title || actions) && (
                <Box
                    display="flex"
                    justifyContent="space-between"
                    alignItems="center"
                    mb={spacing.md}
                >
                    <Box>
                        {title && (
                            <Typography variant="h4" component="h1" gutterBottom>
                                {title}
                            </Typography>
                        )}
                        {subtitle && (
                            <Typography variant="body2" color="text.secondary">
                                {subtitle}
                            </Typography>
                        )}
                    </Box>
                    {actions && <Box>{actions}</Box>}
                </Box>
            )}
            {children}
        </Container>
    );
};

export default PageContainer;
