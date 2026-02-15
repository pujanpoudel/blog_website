/**
 * Dashboard page
 */

import React, { useEffect, useState } from 'react';
import { Grid, Typography, Paper, Box } from '@mui/material';
import { Article, Drafts, Publish } from '@mui/icons-material';
import { PageContainer } from '../components/layout/PageContainer';
import { Card } from '../components/ui/Card';
import { blogAPI } from '../core/api/endpoints';
import { spacing } from '../core/theme/spacing';
import { palette } from '../core/theme/palette';

interface DashboardStats {
    total: number;
    published: number;
    draft: number;
}

const DashboardPage: React.FC = () => {
    const [stats, setStats] = useState<DashboardStats>({
        total: 0,
        published: 0,
        draft: 0,
    });

    useEffect(() => {
        const fetchStats = async () => {
            try {
                const [allBlogs, publishedBlogs, draftBlogs] = await Promise.all([
                    blogAPI.list({ limit: 1 }),
                    blogAPI.list({ status: 'published', limit: 1 }),
                    blogAPI.list({ status: 'draft', limit: 1 }),
                ]);

                setStats({
                    total: allBlogs.total,
                    published: publishedBlogs.total,
                    draft: draftBlogs.total,
                });
            } catch (error) {
                console.error('Failed to fetch stats:', error);
            }
        };

        fetchStats();
    }, []);

    const StatCard: React.FC<{
        title: string;
        value: number;
        icon: React.ReactNode;
        color: string;
    }> = ({ title, value, icon, color }) => (
        <Card sx={{ height: '100%' }}>
            <Box display="flex" alignItems="center" justifyContent="space-between" sx={{ height: '100%', py: 1 }}>
                <Box>
                    <Typography variant="body2" color="text.secondary" fontWeight="medium">
                        {title}
                    </Typography>
                    <Typography variant="h3" fontWeight="bold" sx={{ mt: 0.5 }}>
                        {value}
                    </Typography>
                </Box>
                <Box
                    sx={{
                        width: 48,
                        height: 48,
                        borderRadius: spacing.borderRadius.md,
                        bgcolor: `${color}15`,
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        color: color,
                    }}
                >
                    {icon}
                </Box>
            </Box>
        </Card>
    );

    return (
        <PageContainer title="Dashboard" subtitle="Welcome to your blog management dashboard">
            <Grid container spacing={spacing.md}>
                <Grid item xs={12} sm={6} md={4}>
                    <StatCard
                        title="Total Blogs"
                        value={stats.total}
                        icon={<Article fontSize="large" />}
                        color={palette.primary.main}
                    />
                </Grid>

                <Grid item xs={12} sm={6} md={4}>
                    <StatCard
                        title="Published"
                        value={stats.published}
                        icon={<Publish fontSize="large" />}
                        color={palette.success.main}
                    />
                </Grid>

                <Grid item xs={12} sm={6} md={4}>
                    <StatCard
                        title="Drafts"
                        value={stats.draft}
                        icon={<Drafts fontSize="large" />}
                        color={palette.warning.main}
                    />
                </Grid>
            </Grid>
        </PageContainer>
    );
};

export default DashboardPage;
