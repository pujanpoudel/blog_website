"""AuditLog database model."""
from datetime import datetime
from typing import Optional
from uuid import uuid4
from sqlalchemy import String, Text, DateTime, ForeignKey, Index, JSON, Uuid
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class AuditLog(Base):
    """Audit log for tracking all entity changes."""
    
    __tablename__ = "audit_logs"
    
    # Primary key
    id: Mapped[Uuid] = mapped_column(Uuid, primary_key=True, default=uuid4)
    
    # Entity information
    entity_type: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    entity_id: Mapped[Uuid] = mapped_column(Uuid, nullable=False, index=True)
    
    # Action
    action: Mapped[str] = mapped_column(String(50), nullable=False)  # create, update, delete, publish, etc.
    
    # User who performed the action
    user_id: Mapped[Optional[Uuid]] = mapped_column(
        Uuid,
        ForeignKey("admin_users.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )
    
    # Changes (before/after state)
    changes: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    
    # Request metadata
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    user_agent: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        default=datetime.utcnow, 
        nullable=False,
        index=True
    )
    
    # Composite indexes for common queries
    __table_args__ = (
        Index('idx_audit_entity_type_id', 'entity_type', 'entity_id'),
        Index('idx_audit_user_created', 'user_id', 'created_at'),
    )
    
    def __repr__(self) -> str:
        return f"<AuditLog(id={self.id}, entity_type={self.entity_type}, action={self.action})>"
