/**
 * Main App component with routing and theme
 */

import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, CssBaseline, Box } from '@mui/material';
import { theme } from './core/theme';
import { Header } from './components/layout/Header';
import { Sidebar } from './components/layout/Sidebar';
import { spacing } from './core/theme/spacing';

// Lazy load pages
const LoginPage = React.lazy(() => import('./pages/Login'));
const DashboardPage = React.lazy(() => import('./pages/Dashboard'));
const BlogListPage = React.lazy(() => import('./pages/BlogList'));
const BlogEditorPage = React.lazy(() => import('./pages/BlogEditor'));

// Protected route wrapper
const ProtectedRoute: React.FC<{ children: React.ReactNode }> = ({ children }) => {
    const isAuthenticated = !!localStorage.getItem('access_token');

    if (!isAuthenticated) {
        return <Navigate to="/login" replace />;
    }

    return <>{children}</>;
};

// Layout wrapper
const Layout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
    return (
        <Box sx={{ display: 'flex', minHeight: '100vh' }}>
            <Header />
            <Sidebar open={true} />
            <Box
                component="main"
                sx={{
                    flexGrow: 1,
                    mt: `${spacing.headerHeight}px`,
                    ml: `${spacing.sidebarWidth}px`,
                    width: `calc(100% - ${spacing.sidebarWidth}px)`,
                }}
            >
                {children}
            </Box>
        </Box>
    );
};

function App() {
    return (
        <ThemeProvider theme={theme}>
            <CssBaseline />
            <BrowserRouter>
                <React.Suspense fallback={<div>Loading...</div>}>
                    <Routes>
                        <Route path="/login" element={<LoginPage />} />

                        <Route
                            path="/"
                            element={
                                <ProtectedRoute>
                                    <Layout>
                                        <Navigate to="/dashboard" replace />
                                    </Layout>
                                </ProtectedRoute>
                            }
                        />

                        <Route
                            path="/dashboard"
                            element={
                                <ProtectedRoute>
                                    <Layout>
                                        <DashboardPage />
                                    </Layout>
                                </ProtectedRoute>
                            }
                        />

                        <Route
                            path="/blogs"
                            element={
                                <ProtectedRoute>
                                    <Layout>
                                        <BlogListPage />
                                    </Layout>
                                </ProtectedRoute>
                            }
                        />

                        <Route
                            path="/blogs/new"
                            element={
                                <ProtectedRoute>
                                    <Layout>
                                        <BlogEditorPage />
                                    </Layout>
                                </ProtectedRoute>
                            }
                        />

                        <Route
                            path="/blogs/:id"
                            element={
                                <ProtectedRoute>
                                    <Layout>
                                        <BlogEditorPage />
                                    </Layout>
                                </ProtectedRoute>
                            }
                        />
                    </Routes>
                </React.Suspense>
            </BrowserRouter>
        </ThemeProvider>
    );
}

export default App;
