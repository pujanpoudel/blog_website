/**
 * Loader component - Single Source of Truth for loading states
 */

import React from 'react';
import { Box, CircularProgress, Typography } from '@mui/material';

export interface LoaderProps {
    message?: string;
    size?: number;
    fullScreen?: boolean;
}

export const Loader: React.FC<LoaderProps> = ({
    message,
    size = 40,
    fullScreen = false
}) => {
    const content = (
        <Box
            display="flex"
            flexDirection="column"
            alignItems="center"
            justifyContent="center"
            gap={2}
            sx={fullScreen ? { minHeight: '100vh' } : { py: 4 }}
        >
            <CircularProgress size={size} />
            {message && <Typography variant="body2" color="text.secondary">{message}</Typography>}
        </Box>
    );

    return content;
};

export default Loader;
