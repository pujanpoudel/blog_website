"""AdminUser database model."""
from datetime import datetime
from uuid import uuid4
from sqlalchemy import String, Boolean, DateTime, Index, JSON, Uuid
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class AdminUser(Base):
    """Admin user model for authentication and authorization."""
    
    __tablename__ = "admin_users"
    
    # Primary key
    id: Mapped[Uuid] = mapped_column(Uuid, primary_key=True, default=uuid4)
    
    # Authentication
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    
    # Profile
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(50), default="admin", nullable=False)
    
    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False, index=True)
    
    # Timestamps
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
    
    # Indexes
    __table_args__ = (
        Index('idx_admin_users_email_active', 'email', 'is_active'),
    )
    
    def __repr__(self) -> str:
        return f"<AdminUser(id={self.id}, email={self.email})>"
