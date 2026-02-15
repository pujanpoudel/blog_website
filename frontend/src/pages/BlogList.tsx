/**
 * Blog List Page
 */

import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Box, Chip, IconButton, Tooltip } from '@mui/material';
import { Edit, Delete, Add, Publish, Unpublished } from '@mui/icons-material';
import { PageContainer } from '../components/layout/PageContainer';
import { Button } from '../components/ui/Button';
import { Table, Column } from '../components/ui/Table';
import { ConfirmDialog } from '../components/ui/ConfirmDialog';
import { blogAPI } from '../core/api/endpoints';
import { useBlogStore } from '../features/blogs/store/blogStore';
import { BLOG_STATUS_LABELS, BLOG_STATUS_COLORS } from '../core/constants/status';
import type { Blog } from '../types/blog';
import { spacing } from '../core/theme/spacing';

const BlogListPage: React.FC = () => {
    const navigate = useNavigate();
    const { blogs, total, filters, setBlogs, setFilters, removeBlog, updateBlog } = useBlogStore();
    const [loading, setLoading] = useState(false);
    const [deleteDialog, setDeleteDialog] = useState<{ open: boolean; blog: Blog | null }>({
        open: false,
        blog: null,
    });

    const fetchBlogs = async () => {
        setLoading(true);
        try {
            const response = await blogAPI.list(filters);
            setBlogs(response.items, response.total);
        } catch (error) {
            console.error('Failed to fetch blogs:', error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchBlogs();
    }, [filters]);

    const handleDelete = async (blog: Blog) => {
        try {
            await blogAPI.delete(blog.id);
            removeBlog(blog.id);
            setDeleteDialog({ open: false, blog: null });
        } catch (error) {
            console.error('Failed to delete blog:', error);
        }
    };

    const handlePublish = async (blog: Blog) => {
        try {
            const updated = await blogAPI.publish(blog.id);
            updateBlog(blog.id, updated);
        } catch (error) {
            console.error('Failed to publish blog:', error);
        }
    };

    const handleUnpublish = async (blog: Blog) => {
        try {
            const updated = await blogAPI.unpublish(blog.id);
            updateBlog(blog.id, updated);
        } catch (error) {
            console.error('Failed to unpublish blog:', error);
        }
    };

    const columns: Column<Blog>[] = [
        {
            id: 'title',
            label: 'Title',
            minWidth: 200,
            sortable: true,
        },
        {
            id: 'status',
            label: 'Status',
            minWidth: 100,
            format: (value: string) => (
                <Chip
                    label={BLOG_STATUS_LABELS[value as keyof typeof BLOG_STATUS_LABELS]}
                    color={BLOG_STATUS_COLORS[value as keyof typeof BLOG_STATUS_COLORS]}
                    size="small"
                />
            ),
        },
        {
            id: 'created_at',
            label: 'Created',
            minWidth: 150,
            format: (value: string) => new Date(value).toLocaleDateString(),
        },
        {
            id: 'id',
            label: 'Actions',
            minWidth: 150,
            align: 'right',
            format: (_value: string, row: Blog) => (
                <Box display="flex" gap={spacing.xs} justifyContent="flex-end">
                    <Tooltip title="Edit">
                        <IconButton size="small" onClick={() => navigate(`/blogs/${row.id}`)}>
                            <Edit fontSize="small" />
                        </IconButton>
                    </Tooltip>

                    {row.status === 'published' ? (
                        <Tooltip title="Unpublish">
                            <IconButton size="small" onClick={() => handleUnpublish(row)}>
                                <Unpublished fontSize="small" />
                            </IconButton>
                        </Tooltip>
                    ) : (
                        <Tooltip title="Publish">
                            <IconButton size="small" color="success" onClick={() => handlePublish(row)}>
                                <Publish fontSize="small" />
                            </IconButton>
                        </Tooltip>
                    )}

                    <Tooltip title="Delete">
                        <IconButton
                            size="small"
                            color="error"
                            onClick={() => setDeleteDialog({ open: true, blog: row })}
                        >
                            <Delete fontSize="small" />
                        </IconButton>
                    </Tooltip>
                </Box>
            ),
        },
    ];

    return (
        <>
            <PageContainer
                title="Blogs"
                subtitle="Manage your blog posts"
                actions={
                    <Button
                        variant="contained"
                        startIcon={<Add />}
                        onClick={() => navigate('/blogs/new')}
                    >
                        Create New Blog
                    </Button>
                }
            >
                <Table
                    columns={columns}
                    rows={blogs}
                    page={Math.floor((filters.offset || 0) / (filters.limit || 20))}
                    rowsPerPage={filters.limit || 20}
                    totalRows={total}
                    loading={loading}
                    onPageChange={(page) => {
                        setFilters({ ...filters, offset: page * (filters.limit || 20) });
                    }}
                    onRowsPerPageChange={(rowsPerPage) => {
                        setFilters({ ...filters, limit: rowsPerPage, offset: 0 });
                    }}
                />
            </PageContainer>

            <ConfirmDialog
                open={deleteDialog.open}
                title="Delete Blog"
                message={`Are you sure you want to delete "${deleteDialog.blog?.title}"? This action cannot be undone.`}
                confirmText="Delete"
                confirmColor="error"
                onConfirm={() => deleteDialog.blog && handleDelete(deleteDialog.blog)}
                onCancel={() => setDeleteDialog({ open: false, blog: null })}
            />
        </>
    );
};

export default BlogListPage;
