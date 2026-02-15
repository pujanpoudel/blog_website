"""API dependencies for dependency injection."""
from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models.admin_user import AdminUser
from app.services.auth_service import AuthService
from app.core.exceptions import UnauthorizedException, NotFoundException

# HTTP Bearer token scheme
security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> AdminUser:
    """
    Dependency to get current authenticated user.
    
    Args:
        credentials: HTTP Authorization credentials
        db: Database session
        
    Returns:
        AdminUser: Current authenticated user
        
    Raises:
        HTTPException: If authentication fails
    """
    try:
        auth_service = AuthService(db)
        token = credentials.credentials
        user = await auth_service.get_current_user(token)
        return user
    except (UnauthorizedException, NotFoundException) as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e.message),
            headers={"WWW-Authenticate": "Bearer"},
        )
