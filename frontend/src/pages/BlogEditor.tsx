/**
 * Blog Editor Page (Create/Edit)
 * Simplified version with basic rich text editor
 */

import React, { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { Box, Grid } from '@mui/material';
import { Save, ArrowBack } from '@mui/icons-material';
import { PageContainer } from '../components/layout/PageContainer';
import { Button } from '../components/ui/Button';
import { Input } from '../components/ui/Input';
import { Card } from '../components/ui/Card';
import { blogAPI } from '../core/api/endpoints';
import type { BlogCreate, BlogUpdate } from '../types/blog';
import { spacing } from '../core/theme/spacing';

const BlogEditorPage: React.FC = () => {
    const navigate = useNavigate();
    const { id } = useParams<{ id: string }>();
    const isEditMode = !!id;

    const [loading, setLoading] = useState(false);
    const [formData, setFormData] = useState({
        title: '',
        content: '',
        excerpt: '',
        video_url: '',
    });

    useEffect(() => {
        if (isEditMode && id) {
            fetchBlog(id);
        }
    }, [id, isEditMode]);

    const fetchBlog = async (blogId: string) => {
        try {
            const blog = await blogAPI.get(blogId);
            setFormData({
                title: blog.title,
                content: blog.content,
                excerpt: blog.excerpt || '',
                video_url: blog.video_url || '',
            });
        } catch (error) {
            console.error('Failed to fetch blog:', error);
        }
    };

    const handleSave = async () => {
        setLoading(true);
        try {
            if (isEditMode && id) {
                await blogAPI.update(id, formData as BlogUpdate);
            } else {
                await blogAPI.create(formData as BlogCreate);
            }
            navigate('/blogs');
        } catch (error) {
            console.error('Failed to save blog:', error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <PageContainer
            title={isEditMode ? 'Edit Blog' : 'Create New Blog'}
            subtitle={isEditMode ? 'Update your blog post' : 'Write a new blog post'}
            actions={
                <Box display="flex" gap={spacing.sm}>
                    <Button variant="outlined" startIcon={<ArrowBack />} onClick={() => navigate('/blogs')}>
                        Back
                    </Button>
                    <Button variant="contained" startIcon={<Save />} loading={loading} onClick={handleSave}>
                        Save
                    </Button>
                </Box>
            }
        >
            <Card>
                <Grid container spacing={spacing.md}>
                    <Grid item xs={12}>
                        <Input
                            label="Title"
                            value={formData.title}
                            onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                            required
                            placeholder="Enter blog title"
                        />
                    </Grid>

                    <Grid item xs={12}>
                        <Input
                            label="Excerpt"
                            value={formData.excerpt}
                            onChange={(e) => setFormData({ ...formData, excerpt: e.target.value })}
                            multiline
                            rows={2}
                            placeholder="Brief description of your blog post"
                        />
                    </Grid>

                    <Grid item xs={12}>
                        <Input
                            label="Content"
                            value={formData.content}
                            onChange={(e) => setFormData({ ...formData, content: e.target.value })}
                            multiline
                            rows={15}
                            required
                            placeholder="Write your blog content here..."
                            helperText="Note: CKEditor integration can be added for rich text editing"
                        />
                    </Grid>

                    <Grid item xs={12}>
                        <Input
                            label="Video URL (Optional)"
                            value={formData.video_url}
                            onChange={(e) => setFormData({ ...formData, video_url: e.target.value })}
                            placeholder="https://youtube.com/watch?v=..."
                        />
                    </Grid>
                </Grid>
            </Card>
        </PageContainer>
    );
};

export default BlogEditorPage;
