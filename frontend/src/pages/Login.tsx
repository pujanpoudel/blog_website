/**
 * Login page
 */

import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
    Box,
    Container,
    Typography,
    Paper,
    Alert,
} from '@mui/material';
import { Button } from '../components/ui/Button';
import { Input } from '../components/ui/Input';
import { authAPI } from '../core/api/endpoints';
import { useAuthStore } from '../features/auth/store/authStore';
import { spacing } from '../core/theme/spacing';

const LoginPage: React.FC = () => {
    const navigate = useNavigate();
    const { setTokens, setUser } = useAuthStore();

    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError('');
        setLoading(true);

        try {
            // Login
            const tokens = await authAPI.login({ email, password });
            setTokens(tokens.access_token, tokens.refresh_token);

            // Fetch user profile
            const user = await authAPI.getCurrentUser();
            setUser(user);

            // Navigate to dashboard
            navigate('/dashboard');
        } catch (err: any) {
            setError(err.response?.data?.detail || 'Login failed. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <Box
            sx={{
                minHeight: '100vh',
                width: '100%',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                background: 'linear-gradient(135deg, hsl(250, 65%, 55%) 0%, hsl(280, 70%, 60%) 100%)',
            }}
        >
            <Container maxWidth="sm" sx={{ width: '100%', px: 2 }}>
                <Paper
                    elevation={3}
                    sx={{
                        p: 4,
                        borderRadius: 2,
                        width: '100%',
                        maxWidth: 500,
                        mx: 'auto',
                    }}
                >
                    <Typography variant="h4" component="h1" gutterBottom align="center" fontWeight="bold">
                        Blog Platform
                    </Typography>
                    <Typography variant="body2" color="text.secondary" align="center" sx={{ mb: 3 }}>
                        Admin Dashboard Login
                    </Typography>

                    {error && (
                        <Alert severity="error" sx={{ mb: 2, width: '100%' }}>
                            {error}
                        </Alert>
                    )}

                    <Box component="form" onSubmit={handleSubmit} sx={{ width: '100%' }} noValidate>
                        <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2, width: '100%' }}>
                            <Box sx={{ width: '100%' }}>
                                <Input
                                    label="Email"
                                    type="email"
                                    value={email}
                                    onChange={(e) => setEmail(e.target.value)}
                                    required
                                    autoFocus
                                    fullWidth
                                />
                            </Box>

                            <Box sx={{ width: '100%' }}>
                                <Input
                                    label="Password"
                                    type="password"
                                    value={password}
                                    onChange={(e) => setPassword(e.target.value)}
                                    required
                                    fullWidth
                                />
                            </Box>

                            <Box sx={{ width: '100%', mt: 1 }}>
                                <Button
                                    type="submit"
                                    fullWidth
                                    loading={loading}
                                >
                                    Login
                                </Button>
                            </Box>
                        </Box>
                    </Box>
                </Paper>
            </Container>
        </Box>
    );
};

export default LoginPage;
