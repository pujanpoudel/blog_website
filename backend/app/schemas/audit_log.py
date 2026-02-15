"""AuditLog Pydantic schemas."""
from datetime import datetime
from typing import Optional, Dict, Any
from uuid import UUID
from pydantic import BaseModel, ConfigDict


class AuditLogResponse(BaseModel):
    """Schema for audit log response."""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    entity_type: str
    entity_id: UUID
    action: str
    user_id: Optional[UUID] = None
    changes: Dict[str, Any]
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    created_at: datetime


class AuditLogListResponse(BaseModel):
    """Schema for paginated audit log list."""
    total: int
    offset: int
    limit: int
    items: list[AuditLogResponse]
