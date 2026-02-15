"""Blog database model."""
from datetime import datetime
from typing import Optional
from uuid import uuid4
from sqlalchemy import String, Text, DateTime, ForeignKey, Index, JSON, Uuid
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Blog(Base):
    """Blog post model."""
    
    __tablename__ = "blogs"
    
    # Primary key
    id: Mapped[Uuid] = mapped_column(Uuid, primary_key=True, default=uuid4)
    
    # Content
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    slug: Mapped[str] = mapped_column(String(500), unique=True, nullable=False, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    excerpt: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Media
    featured_image_url: Mapped[Optional[str]] = mapped_column(String(1000), nullable=True)
    video_url: Mapped[Optional[str]] = mapped_column(String(1000), nullable=True)
    
    # Status
    status: Mapped[str] = mapped_column(
        String(20), 
        default="draft", 
        nullable=False, 
        index=True
    )  # draft, published, archived
    
    # Relationships
    author_id: Mapped[Optional[Uuid]] = mapped_column(
        Uuid,
        ForeignKey("admin_users.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )
    
    # Timestamps
    published_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), 
        nullable=True,
        index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        default=datetime.utcnow, 
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        default=datetime.utcnow, 
        onupdate=datetime.utcnow,
        nullable=False
    )
    
    # Metadata (flexible JSON field)
    extra_metadata: Mapped[dict] = mapped_column(
        "extra_metadata",
        JSON, 
        default=dict, 
        nullable=False
    )
    
    # Composite indexes
    __table_args__ = (
        Index('idx_blogs_status_published', 'status', 'published_at'),
        Index('idx_blogs_author_status', 'author_id', 'status'),
    )
    
    def __repr__(self) -> str:
        return f"<Blog(id={self.id}, title={self.title}, status={self.status})>"
