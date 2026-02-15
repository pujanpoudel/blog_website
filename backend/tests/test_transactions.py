"""Tests for transaction rollback behavior."""
import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.blog import Blog
from app.models.audit_log import AuditLog
from app.repositories.blog import BlogRepository
from app.schemas.blog import BlogCreate
from uuid import uuid4


@pytest.mark.asyncio
class TestTransactionRollback:
    """Test suite for transaction atomicity and rollback."""
    
    async def test_transaction_commits_both_blog_and_audit(self, test_db: AsyncSession, test_user):
        """Test that successful operations commit both blog and audit log."""
        blog_repo = BlogRepository(test_db)
        
        async with test_db.begin():
            # Create blog
            blog = Blog(
                title="Test Blog",
                slug="test-blog",
                content="Content",
                author_id=test_user.id,
                status="draft"
            )
            blog = await blog_repo.create(blog)
            
            # Create audit log
            audit = AuditLog(
                entity_type="blog",
                entity_id=blog.id,
                action="create",
                user_id=test_user.id,
                changes={"new": {"title": "Test Blog"}}
            )
            test_db.add(audit)
        
        # Verify both were saved
        result = await test_db.execute(select(Blog))
        blogs = result.scalars().all()
        assert len(blogs) == 1
        
        result = await test_db.execute(select(AuditLog))
        audits = result.scalars().all()
        assert len(audits) == 1
    
    async def test_transaction_rollback_on_error(self, test_db: AsyncSession, test_user):
        """Test that errors rollback entire transaction."""
        blog_repo = BlogRepository(test_db)
        
        try:
            async with test_db.begin():
                # Create blog
                blog = Blog(
                    title="Test Blog",
                    slug="test-blog",
                    content="Content",
                    author_id=test_user.id,
                    status="draft"
                )
                blog = await blog_repo.create(blog)
                
                # Create audit log
                audit = AuditLog(
                    entity_type="blog",
                    entity_id=blog.id,
                    action="create",
                    user_id=test_user.id,
                    changes={"new": {"title": "Test Blog"}}
                )
                test_db.add(audit)
                
                # Force an error
                raise Exception("Simulated error")
        except Exception:
            pass
        
        # Verify nothing was saved
        result = await test_db.execute(select(Blog))
        blogs = result.scalars().all()
        assert len(blogs) == 0
        
        result = await test_db.execute(select(AuditLog))
        audits = result.scalars().all()
        assert len(audits) == 0
    
    async def test_partial_writes_prevented(self, test_db: AsyncSession, test_user):
        """Test that partial writes are impossible."""
        blog_repo = BlogRepository(test_db)
        
        # Attempt operation that fails after blog creation
        try:
            async with test_db.begin():
                blog = Blog(
                    title="Test Blog",
                    slug="test-blog",
                    content="Content",
                    author_id=test_user.id,
                    status="draft"
                )
                blog = await blog_repo.create(blog)
                await test_db.flush()
                
                # Simulate failure before audit log
                raise ValueError("Simulated failure")
        except ValueError:
            pass
        
        # Verify blog was not saved
        result = await test_db.execute(select(Blog))
        blogs = result.scalars().all()
        assert len(blogs) == 0
