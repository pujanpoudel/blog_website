"""Audit logging utilities."""
from typing import Optional, Dict, Any
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.audit_log import AuditLog


async def create_audit_log(
    session: AsyncSession,
    entity_type: str,
    entity_id: UUID,
    action: str,
    user_id: Optional[UUID] = None,
    changes: Optional[Dict[str, Any]] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
) -> AuditLog:
    """
    Create an audit log entry.
    
    This function should be called within an active database transaction
    to ensure atomicity with the operation being audited.
    
    Args:
        session: Active database session
        entity_type: Type of entity ('blog', 'admin_user', etc.)
        entity_id: UUID of the entity
        action: Action performed ('create', 'update', 'delete', 'publish', etc.)
        user_id: UUID of user performing the action
        changes: Dictionary of changes (before/after state)
        ip_address: IP address of the request
        user_agent: User agent string
        
    Returns:
        AuditLog: Created audit log entry
    """
    audit_log = AuditLog(
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        user_id=user_id,
        changes=changes or {},
        ip_address=ip_address,
        user_agent=user_agent,
    )
    
    session.add(audit_log)
    await session.flush()
    
    return audit_log
