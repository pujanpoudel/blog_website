"""Blog API routes."""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.services.blog_service import BlogService
from app.schemas.blog import (
    BlogCreate,
    BlogUpdate,
    BlogResponse,
    BlogListResponse,
)
from app.models.admin_user import AdminUser
from app.api.deps import get_current_user
from app.core.exceptions import NotFoundException, DuplicateException, ValidationException

router = APIRouter(prefix="/blogs", tags=["Blogs"])


def get_client_info(request: Request) -> tuple[Optional[str], Optional[str]]:
    """Extract client IP and user agent from request."""
    ip_address = request.client.host if request.client else None
    user_agent = request.headers.get("user-agent")
    return ip_address, user_agent


@router.get("", response_model=BlogListResponse)
async def list_blogs(
    offset: int = 0,
    limit: int = 20,
    status: Optional[str] = None,
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Get paginated list of blogs with optional filters.
    
    Requires authentication.
    """
    blog_service = BlogService(db)
    blogs, total = await blog_service.get_blog_list(
        offset=offset,
        limit=limit,
        status=status,
        search=search
    )
    
    return BlogListResponse(
        total=total,
        offset=offset,
        limit=limit,
        items=blogs
    )


@router.post("", response_model=BlogResponse, status_code=status.HTTP_201_CREATED)
async def create_blog(
    blog_data: BlogCreate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Create a new blog.
    
    Requires authentication.
    """
    try:
        blog_service = BlogService(db)
        ip_address, user_agent = get_client_info(request)
        
        blog = await blog_service.create_blog(
            blog_data=blog_data,
            author_id=current_user.id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return blog
    except (DuplicateException, ValidationException) as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e.message)
        )


@router.get("/{blog_id}", response_model=BlogResponse)
async def get_blog(
    blog_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Get a single blog by ID.
    
    Requires authentication.
    """
    try:
        blog_service = BlogService(db)
        blog = await blog_service.get_blog(blog_id)
        return blog
    except NotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e.message)
        )


@router.put("/{blog_id}", response_model=BlogResponse)
async def update_blog(
    blog_id: UUID,
    blog_data: BlogUpdate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Update a blog.
    
    Requires authentication.
    """
    try:
        blog_service = BlogService(db)
        ip_address, user_agent = get_client_info(request)
        
        blog = await blog_service.update_blog(
            blog_id=blog_id,
            blog_data=blog_data,
            user_id=current_user.id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return blog
    except NotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e.message)
        )
    except ValidationException as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e.message)
        )


@router.delete("/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_blog(
    blog_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Delete a blog.
    
    Requires authentication.
    """
    try:
        blog_service = BlogService(db)
        ip_address, user_agent = get_client_info(request)
        
        await blog_service.delete_blog(
            blog_id=blog_id,
            user_id=current_user.id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return None
    except NotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e.message)
        )


@router.post("/{blog_id}/publish", response_model=BlogResponse)
async def publish_blog(
    blog_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Publish a blog.
    
    Requires authentication.
    """
    try:
        blog_service = BlogService(db)
        ip_address, user_agent = get_client_info(request)
        
        blog = await blog_service.publish_blog(
            blog_id=blog_id,
            user_id=current_user.id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return blog
    except NotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e.message)
        )


@router.post("/{blog_id}/unpublish", response_model=BlogResponse)
async def unpublish_blog(
    blog_id: UUID,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Unpublish a blog (set to draft).
    
    Requires authentication.
    """
    try:
        blog_service = BlogService(db)
        ip_address, user_agent = get_client_info(request)
        
        blog = await blog_service.unpublish_blog(
            blog_id=blog_id,
            user_id=current_user.id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return blog
    except NotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e.message)
        )
