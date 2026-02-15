"""Tests for blog endpoints."""
import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.blog import Blog
from app.models.audit_log import AuditLog
from sqlalchemy import select


@pytest.mark.asyncio
class TestBlogEndpoints:
    """Test suite for blog endpoints."""
    
    async def test_create_blog_success(self, client: AsyncClient, auth_headers: dict, test_db: AsyncSession):
        """Test successful blog creation with audit log."""
        response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={
                "title": "Test Blog Post",
                "content": "This is the content of the test blog post.",
                "excerpt": "Test excerpt"
            }
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Blog Post"
        assert data["slug"] == "test-blog-post"
        assert data["content"] == "This is the content of the test blog post."
        assert data["status"] == "draft"
        
        # Verify audit log was created
        result = await test_db.execute(
            select(AuditLog).where(
                AuditLog.entity_type == "blog",
                AuditLog.action == "create"
            )
        )
        audit_log = result.scalar_one()
        assert audit_log is not None
        assert audit_log.changes["new"]["title"] == "Test Blog Post"
    
    async def test_create_blog_slug_generation(self, client: AsyncClient, auth_headers: dict):
        """Test slug generation from title."""
        response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={
                "title": "Test Blog With Special #@$% Characters!",
                "content": "Content here"
            }
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["slug"] == "test-blog-with-special-characters"
    
    async def test_create_blog_unique_slug(self, client: AsyncClient, auth_headers: dict):
        """Test unique slug generation for duplicate titles."""
        # Create first blog
        await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={
                "title": "Duplicate Title",
                "content": "First blog"
            }
        )
        
        # Create second blog with same title
        response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={
                "title": "Duplicate Title",
                "content": "Second blog"
            }
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["slug"] == "duplicate-title-1"
    
    async def test_create_blog_unauthorized(self, client: AsyncClient):
        """Test blog creation without authentication."""
        response = await client.post(
            "/api/v1/blogs",
            json={
                "title": "Test Blog",
                "content": "Content"
            }
        )
        
        assert response.status_code == 403
    
    async def test_get_blog_list(self, client: AsyncClient, auth_headers: dict):
        """Test getting blog list."""
        # Create multiple blogs
        for i in range(3):
            await client.post(
                "/api/v1/blogs",
                headers=auth_headers,
                json={
                    "title": f"Blog {i}",
                    "content": f"Content {i}"
                }
            )
        
        # Get list
        response = await client.get(
            "/api/v1/blogs",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 3
        assert len(data["items"]) == 3
        assert data["offset"] == 0
        assert data["limit"] == 20
    
    async def test_get_blog_list_pagination(self, client: AsyncClient, auth_headers: dict):
        """Test blog list pagination."""
        # Create 5 blogs
        for i in range(5):
            await client.post(
                "/api/v1/blogs",
                headers=auth_headers,
                json={
                    "title": f"Blog {i}",
                    "content": f"Content {i}"
                }
            )
        
        # Get page 2 with limit 2
        response = await client.get(
            "/api/v1/blogs?offset=2&limit=2",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 5
        assert len(data["items"]) == 2
        assert data["offset"] == 2
        assert data["limit"] == 2
    
    async def test_get_blog_list_filter_status(self, client: AsyncClient, auth_headers: dict):
        """Test blog list filtering by status."""
        # Create draft blog
        response1 = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={"title": "Draft Blog", "content": "Content"}
        )
        blog_id = response1.json()["id"]
        
        # Publish it
        await client.post(
            f"/api/v1/blogs/{blog_id}/publish",
            headers=auth_headers
        )
        
        # Create another draft
        await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={"title": "Another Draft", "content": "Content"}
        )
        
        # Filter by published
        response = await client.get(
            "/api/v1/blogs?status=published",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 1
        assert data["items"][0]["status"] == "published"
    
    async def test_get_blog_by_id(self, client: AsyncClient, auth_headers: dict):
        """Test getting a single blog by ID."""
        # Create blog
        create_response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={"title": "Test Blog", "content": "Content"}
        )
        blog_id = create_response.json()["id"]
        
        # Get blog
        response = await client.get(
            f"/api/v1/blogs/{blog_id}",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == blog_id
        assert data["title"] == "Test Blog"
    
    async def test_get_blog_not_found(self, client: AsyncClient, auth_headers: dict):
        """Test getting non-existent blog."""
        response = await client.get(
            "/api/v1/blogs/00000000-0000-0000-0000-000000000000",
            headers=auth_headers
        )
        
        assert response.status_code == 404
    
    async def test_update_blog_success(self, client: AsyncClient, auth_headers: dict, test_db: AsyncSession):
        """Test successful blog update with audit log."""
        # Create blog
        create_response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={"title": "Original Title", "content": "Original content"}
        )
        blog_id = create_response.json()["id"]
        
        # Update blog
        response = await client.put(
            f"/api/v1/blogs/{blog_id}",
            headers=auth_headers,
            json={
                "title": "Updated Title",
                "content": "Updated content"
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["slug"] == "updated-title"
        assert data["content"] == "Updated content"
        
        # Verify audit log
        result = await test_db.execute(
            select(AuditLog).where(
                AuditLog.entity_type == "blog",
                AuditLog.action == "update"
            )
        )
        audit_log = result.scalar_one()
        assert audit_log is not None
        assert audit_log.changes["old"]["title"] == "Original Title"
        assert audit_log.changes["new"]["title"] == "Updated Title"
    
    async def test_delete_blog_success(self, client: AsyncClient, auth_headers: dict, test_db: AsyncSession):
        """Test successful blog deletion with audit log."""
        # Create blog
        create_response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={"title": "To Delete", "content": "Content"}
        )
        blog_id = create_response.json()["id"]
        
        # Delete blog
        response = await client.delete(
            f"/api/v1/blogs/{blog_id}",
            headers=auth_headers
        )
        
        assert response.status_code == 204
        
        # Verify blog is deleted
        result = await test_db.execute(
            select(Blog).where(Blog.id == blog_id)
        )
        blog = result.scalar_one_or_none()
        assert blog is None
        
        # Verify audit log
        result = await test_db.execute(
            select(AuditLog).where(
                AuditLog.entity_type == "blog",
                AuditLog.action == "delete"
            )
        )
        audit_log = result.scalar_one()
        assert audit_log is not None
    
    async def test_publish_blog(self, client: AsyncClient, auth_headers: dict, test_db: AsyncSession):
        """Test publishing a blog."""
        # Create blog
        create_response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={"title": "To Publish", "content": "Content"}
        )
        blog_id = create_response.json()["id"]
        
        # Publish blog
        response = await client.post(
            f"/api/v1/blogs/{blog_id}/publish",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "published"
        assert data["published_at"] is not None
        
        # Verify audit log
        result = await test_db.execute(
            select(AuditLog).where(
                AuditLog.entity_type == "blog",
                AuditLog.action == "publish"
            )
        )
        audit_log = result.scalar_one()
        assert audit_log is not None
    
    async def test_unpublish_blog(self, client: AsyncClient, auth_headers: dict):
        """Test unpublishing a blog."""
        # Create and publish blog
        create_response = await client.post(
            "/api/v1/blogs",
            headers=auth_headers,
            json={"title": "To Unpublish", "content": "Content"}
        )
        blog_id = create_response.json()["id"]
        
        await client.post(
            f"/api/v1/blogs/{blog_id}/publish",
            headers=auth_headers
        )
        
        # Unpublish blog
        response = await client.post(
            f"/api/v1/blogs/{blog_id}/unpublish",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "draft"
