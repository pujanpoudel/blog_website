"""Blog Pydantic schemas."""
from datetime import datetime
from typing import Optional, Dict, Any
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict, field_validator


class BlogBase(BaseModel):
    """Base schema for Blog."""
    title: str = Field(..., min_length=1, max_length=500)
    content: str = Field(..., min_length=1)
    excerpt: Optional[str] = Field(None, max_length=1000)
    video_url: Optional[str] = Field(None, max_length=1000)


class BlogCreate(BlogBase):
    """Schema for creating a new blog."""
    featured_image_url: Optional[str] = Field(None, max_length=1000)
    
    @field_validator('title')
    @classmethod
    def validate_title(cls, v: str) -> str:
        """Validate title is not empty after stripping."""
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()


class BlogUpdate(BaseModel):
    """Schema for updating a blog."""
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    content: Optional[str] = Field(None, min_length=1)
    excerpt: Optional[str] = Field(None, max_length=1000)
    featured_image_url: Optional[str] = Field(None, max_length=1000)
    video_url: Optional[str] = Field(None, max_length=1000)


class BlogResponse(BlogBase):
    """Schema for blog response."""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    slug: str
    featured_image_url: Optional[str] = None
    status: str
    author_id: Optional[UUID] = None
    published_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    extra_metadata: Dict[str, Any] = Field(default_factory=dict)


class BlogListResponse(BaseModel):
    """Schema for paginated blog list response."""
    total: int
    offset: int
    limit: int
    items: list[BlogResponse]


class BlogStatusUpdate(BaseModel):
    """Schema for updating blog status."""
    status: str = Field(..., pattern="^(draft|published|archived)$")
