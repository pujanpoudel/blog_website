"""AdminUser repository."""
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.admin_user import AdminUser
from app.repositories.base import BaseRepository


class AdminUserRepository(BaseRepository[AdminUser]):
    """Repository for AdminUser operations."""
    
    def __init__(self, session: AsyncSession):
        super().__init__(AdminUser, session)
    
    async def get_by_email(self, email: str) -> Optional[AdminUser]:
        """
        Get admin user by email.
        
        Args:
            email: User email
            
        Returns:
            Optional[AdminUser]: User if found, None otherwise
        """
        result = await self.session.execute(
            select(AdminUser).where(AdminUser.email == email)
        )
        return result.scalar_one_or_none()
    
    async def get_active_by_email(self, email: str) -> Optional[AdminUser]:
        """
        Get active admin user by email.
        
        Args:
            email: User email
            
        Returns:
            Optional[AdminUser]: Active user if found, None otherwise
        """
        result = await self.session.execute(
            select(AdminUser).where(
                AdminUser.email == email,
                AdminUser.is_active == True
            )
        )
        return result.scalar_one_or_none()
