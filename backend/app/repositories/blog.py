"""Blog repository."""
from typing import Optional, List
from uuid import UUID
from sqlalchemy import select, or_, desc
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.blog import Blog
from app.repositories.base import BaseRepository


class BlogRepository(BaseRepository[Blog]):
    """Repository for Blog operations."""
    
    def __init__(self, session: AsyncSession):
        super().__init__(Blog, session)
    
    async def get_by_slug(self, slug: str) -> Optional[Blog]:
        """
        Get blog by slug.
        
        Args:
            slug: Blog slug
            
        Returns:
            Optional[Blog]: Blog if found, None otherwise
        """
        result = await self.session.execute(
            select(Blog).where(Blog.slug == slug)
        )
        return result.scalar_one_or_none()
    
    async def get_list(
        self,
        offset: int = 0,
        limit: int = 20,
        status: Optional[str] = None,
        author_id: Optional[UUID] = None,
        search: Optional[str] = None
    ) -> List[Blog]:
        """
        Get paginated and filtered blog list.
        
        Args:
            offset: Pagination offset
            limit: Pagination limit
            status: Optional status filter
            author_id: Optional author filter
            search: Optional search term for title/excerpt
            
        Returns:
            List[Blog]: List of blogs
        """
        query = select(Blog)
        
        # Apply filters
        if status:
            query = query.where(Blog.status == status)
        
        if author_id:
            query = query.where(Blog.author_id == author_id)
        
        if search:
            search_term = f"%{search}%"
            query = query.where(
                or_(
                    Blog.title.ilike(search_term),
                    Blog.excerpt.ilike(search_term)
                )
            )
        
        # Order by published date (newest first) or created date
        query = query.order_by(desc(Blog.published_at), desc(Blog.created_at))
        
        # Apply pagination
        query = query.offset(offset).limit(limit)
        
        result = await self.session.execute(query)
        return list(result.scalars().all())
    
    async def count_filtered(
        self,
        status: Optional[str] = None,
        author_id: Optional[UUID] = None,
        search: Optional[str] = None
    ) -> int:
        """
        Count blogs with filters.
        
        Args:
            status: Optional status filter
            author_id: Optional author filter
            search: Optional search term
            
        Returns:
            int: Count of matching blogs
        """
        from sqlalchemy import func
        
        query = select(func.count()).select_from(Blog)
        
        if status:
            query = query.where(Blog.status == status)
        
        if author_id:
            query = query.where(Blog.author_id == author_id)
        
        if search:
            search_term = f"%{search}%"
            query = query.where(
                or_(
                    Blog.title.ilike(search_term),
                    Blog.excerpt.ilike(search_term)
                )
            )
        
        result = await self.session.execute(query)
        return result.scalar_one()
