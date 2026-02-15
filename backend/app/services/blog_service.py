"""Blog service with business logic."""
import re
from datetime import datetime
from typing import Optional, List, Tuple
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.blog import Blog
from app.repositories.blog import BlogRepository
from app.core.audit import create_audit_log
from app.core.exceptions import NotFoundException, DuplicateException, ValidationException
from app.schemas.blog import BlogCreate, BlogUpdate


class BlogService:
    """Service for blog operations with business logic."""
    
    def __init__(self, session: AsyncSession):
        """
        Initialize blog service.
        
        Args:
            session: Async database session
        """
        self.session = session
        self.blog_repo = BlogRepository(session)
    
    def generate_slug(self, title: str) -> str:
        """
        Generate URL-safe slug from title.
        
        Args:
            title: Blog title
            
        Returns:
            str: URL-safe slug
        """
        # Convert to lowercase
        slug = title.lower()
        
        # Replace spaces and special characters with hyphens
        slug = re.sub(r'[^\w\s-]', '', slug)
        slug = re.sub(r'[-\s]+', '-', slug)
        
        # Remove leading/trailing hyphens
        slug = slug.strip('-')
        
        # Limit length
        slug = slug[:500]
        
        return slug
    
    async def ensure_unique_slug(self, slug: str, exclude_id: Optional[UUID] = None) -> str:
        """
        Ensure slug is unique, appending number if needed.
        
        Args:
            slug: Proposed slug
            exclude_id: Optional blog ID to exclude from uniqueness check
            
        Returns:
            str: Unique slug
        """
        original_slug = slug
        counter = 1
        
        while True:
            existing = await self.blog_repo.get_by_slug(slug)
            
            # If no existing blog or it's the same blog we're updating
            if not existing or (exclude_id and existing.id == exclude_id):
                return slug
            
            # Append counter to make unique
            slug = f"{original_slug}-{counter}"
            counter += 1
            
            # Safety limit
            if counter > 100:
                raise ValidationException("Could not generate unique slug")
    
    async def create_blog(
        self,
        blog_data: BlogCreate,
        author_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> Blog:
        """
        Create a new blog with audit logging.
        
        Args:
            blog_data: Blog creation data
            author_id: Author's user ID
            ip_address: Request IP address
            user_agent: Request user agent
            
        Returns:
            Blog: Created blog
        """
        if not self.session.in_transaction():
            async with self.session.begin():
                return await self._create_blog_internal(blog_data, author_id, ip_address, user_agent)
        return await self._create_blog_internal(blog_data, author_id, ip_address, user_agent)

    async def _create_blog_internal(
        self,
        blog_data: BlogCreate,
        author_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> Blog:
        # Generate unique slug
        slug = self.generate_slug(blog_data.title)
        slug = await self.ensure_unique_slug(slug)
        
        # Create blog
        blog = Blog(
            title=blog_data.title,
            slug=slug,
            content=blog_data.content,
            excerpt=blog_data.excerpt,
            featured_image_url=blog_data.featured_image_url,
            video_url=blog_data.video_url,
            author_id=author_id,
            status="draft"
        )
        
        blog = await self.blog_repo.create(blog)
        
        # Create audit log
        await create_audit_log(
            session=self.session,
            entity_type="blog",
            entity_id=blog.id,
            action="create",
            user_id=author_id,
            changes={"new": blog_data.model_dump()},
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        return blog
    
    async def update_blog(
        self,
        blog_id: UUID,
        blog_data: BlogUpdate,
        user_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> Blog:
        """
        Update a blog with audit logging.
        
        Args:
            blog_id: Blog ID
            blog_data: Blog update data
            user_id: User performing the update
            ip_address: Request IP address
            user_agent: Request user agent
            
        Returns:
            Blog: Updated blog
            
        Raises:
            NotFoundException: If blog not found
        """
        if not self.session.in_transaction():
            async with self.session.begin():
                return await self._update_blog_internal(blog_id, blog_data, user_id, ip_address, user_agent)
        return await self._update_blog_internal(blog_id, blog_data, user_id, ip_address, user_agent)

    async def _update_blog_internal(
        self,
        blog_id: UUID,
        blog_data: BlogUpdate,
        user_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> Blog:
        # Get existing blog
        existing_blog = await self.blog_repo.get_by_id(blog_id)
        if not existing_blog:
            raise NotFoundException("Blog not found")
        
        # Store old state for audit
        old_state = {
            "title": existing_blog.title,
            "content": existing_blog.content,
            "excerpt": existing_blog.excerpt,
            "featured_image_url": existing_blog.featured_image_url,
            "video_url": existing_blog.video_url
        }
        
        # Prepare update values
        update_values = blog_data.model_dump(exclude_unset=True)
        
        # Update slug if title changed
        if "title" in update_values:
            new_slug = self.generate_slug(update_values["title"])
            new_slug = await self.ensure_unique_slug(new_slug, exclude_id=blog_id)
            update_values["slug"] = new_slug
        
        # Update timestamp
        update_values["updated_at"] = datetime.utcnow()
        
        # Update blog
        blog = await self.blog_repo.update_by_id(blog_id, update_values)
        
        # Create audit log
        await create_audit_log(
            session=self.session,
            entity_type="blog",
            entity_id=blog_id,
            action="update",
            user_id=user_id,
            changes={"old": old_state, "new": update_values},
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        return blog
    
    async def delete_blog(
        self,
        blog_id: UUID,
        user_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> bool:
        """
        Delete a blog with audit logging.
        
        Args:
            blog_id: Blog ID
            user_id: User performing the deletion
            ip_address: Request IP address
            user_agent: Request user agent
            
        Returns:
            bool: True if deleted
            
        Raises:
            NotFoundException: If blog not found
        """
        if not self.session.in_transaction():
            async with self.session.begin():
                return await self._delete_blog_internal(blog_id, user_id, ip_address, user_agent)
        return await self._delete_blog_internal(blog_id, user_id, ip_address, user_agent)

    async def _delete_blog_internal(
        self,
        blog_id: UUID,
        user_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> bool:
        # Get existing blog for audit
        existing_blog = await self.blog_repo.get_by_id(blog_id)
        if not existing_blog:
            raise NotFoundException("Blog not found")
        
        old_state = {
            "title": existing_blog.title,
            "slug": existing_blog.slug,
            "status": existing_blog.status
        }
        
        # Delete blog
        deleted = await self.blog_repo.delete_by_id(blog_id)
        
        # Create audit log
        await create_audit_log(
            session=self.session,
            entity_type="blog",
            entity_id=blog_id,
            action="delete",
            user_id=user_id,
            changes={"old": old_state},
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        return deleted
    
    async def publish_blog(
        self,
        blog_id: UUID,
        user_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> Blog:
        """
        Publish a blog.
        
        Args:
            blog_id: Blog ID
            user_id: User performing the action
            ip_address: Request IP address
            user_agent: Request user agent
            
        Returns:
            Blog: Published blog
        """
        async with self.session.begin():
            blog = await self.blog_repo.get_by_id(blog_id)
            if not blog:
                raise NotFoundException("Blog not found")
            
            old_status = blog.status
            
            # Update status and published date
            blog = await self.blog_repo.update_by_id(
                blog_id,
                {
                    "status": "published",
                    "published_at": datetime.utcnow(),
                    "updated_at": datetime.utcnow()
                }
            )
            
            # Create audit log
            await create_audit_log(
                session=self.session,
                entity_type="blog",
                entity_id=blog_id,
                action="publish",
                user_id=user_id,
                changes={"old_status": old_status, "new_status": "published"},
                ip_address=ip_address,
                user_agent=user_agent
            )
        
        return blog
    
    async def unpublish_blog(
        self,
        blog_id: UUID,
        user_id: UUID,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> Blog:
        """
        Unpublish a blog (set to draft).
        
        Args:
            blog_id: Blog ID
            user_id: User performing the action
            ip_address: Request IP address
            user_agent: Request user agent
            
        Returns:
            Blog: Unpublished blog
        """
        async with self.session.begin():
            blog = await self.blog_repo.get_by_id(blog_id)
            if not blog:
                raise NotFoundException("Blog not found")
            
            old_status = blog.status
            
            # Update status
            blog = await self.blog_repo.update_by_id(
                blog_id,
                {
                    "status": "draft",
                    "updated_at": datetime.utcnow()
                }
            )
            
            # Create audit log
            await create_audit_log(
                session=self.session,
                entity_type="blog",
                entity_id=blog_id,
                action="unpublish",
                user_id=user_id,
                changes={"old_status": old_status, "new_status": "draft"},
                ip_address=ip_address,
                user_agent=user_agent
            )
        
        return blog
    
    async def get_blog_list(
        self,
        offset: int = 0,
        limit: int = 20,
        status: Optional[str] = None,
        author_id: Optional[UUID] = None,
        search: Optional[str] = None
    ) -> Tuple[List[Blog], int]:
        """
        Get paginated blog list with total count.
        
        Args:
            offset: Pagination offset
            limit: Pagination limit
            status: Optional status filter
            author_id: Optional author filter
            search: Optional search term
            
        Returns:
            Tuple[List[Blog], int]: List of blogs and total count
        """
        blogs = await self.blog_repo.get_list(
            offset=offset,
            limit=limit,
            status=status,
            author_id=author_id,
            search=search
        )
        
        total = await self.blog_repo.count_filtered(
            status=status,
            author_id=author_id,
            search=search
        )
        
        return blogs, total
    
    async def get_blog(self, blog_id: UUID) -> Blog:
        """
        Get a single blog by ID.
        
        Args:
            blog_id: Blog ID
            
        Returns:
            Blog: Blog instance
            
        Raises:
            NotFoundException: If blog not found
        """
        blog = await self.blog_repo.get_by_id(blog_id)
        if not blog:
            raise NotFoundException("Blog not found")
        return blog
