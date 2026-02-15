"""AuditLog repository."""
from typing import List, Optional
from uuid import UUID
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.audit_log import AuditLog
from app.repositories.base import BaseRepository


class AuditLogRepository(BaseRepository[AuditLog]):
    """Repository for AuditLog operations."""
    
    def __init__(self, session: AsyncSession):
        super().__init__(AuditLog, session)
    
    async def get_by_entity(
        self,
        entity_type: str,
        entity_id: UUID,
        offset: int = 0,
        limit: int = 50
    ) -> List[AuditLog]:
        """
        Get audit logs for a specific entity.
        
        Args:
            entity_type: Type of entity
            entity_id: Entity UUID
            offset: Pagination offset
            limit: Pagination limit
            
        Returns:
            List[AuditLog]: List of audit logs
        """
        result = await self.session.execute(
            select(AuditLog)
            .where(
                AuditLog.entity_type == entity_type,
                AuditLog.entity_id == entity_id
            )
            .order_by(desc(AuditLog.created_at))
            .offset(offset)
            .limit(limit)
        )
        return list(result.scalars().all())
    
    async def get_by_user(
        self,
        user_id: UUID,
        offset: int = 0,
        limit: int = 50
    ) -> List[AuditLog]:
        """
        Get audit logs for a specific user.
        
        Args:
            user_id: User UUID
            offset: Pagination offset
            limit: Pagination limit
            
        Returns:
            List[AuditLog]: List of audit logs
        """
        result = await self.session.execute(
            select(AuditLog)
            .where(AuditLog.user_id == user_id)
            .order_by(desc(AuditLog.created_at))
            .offset(offset)
            .limit(limit)
        )
        return list(result.scalars().all())
