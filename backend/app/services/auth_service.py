"""Authentication service."""
from typing import Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.admin_user import AdminUser
from app.repositories.admin_user import AdminUserRepository
from app.core.security import (
    verify_password,
    get_password_hash,
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_token_type
)
from app.core.exceptions import UnauthorizedException, NotFoundException
from app.schemas.auth import TokenResponse


class AuthService:
    """Service for authentication operations."""
    
    def __init__(self, session: AsyncSession):
        """
        Initialize auth service.
        
        Args:
            session: Async database session
        """
        self.session = session
        self.user_repo = AdminUserRepository(session)
    
    async def authenticate_user(self, email: str, password: str) -> AdminUser:
        """
        Authenticate a user with email and password.
        
        Args:
            email: User email
            password: Plain text password
            
        Returns:
            AdminUser: Authenticated user
            
        Raises:
            UnauthorizedException: If credentials are invalid
        """
        user = await self.user_repo.get_active_by_email(email)
        
        if not user:
            raise UnauthorizedException("Invalid email or password")
        
        if not verify_password(password, user.hashed_password):
            raise UnauthorizedException("Invalid email or password")
        
        return user
    
    async def login(self, email: str, password: str) -> TokenResponse:
        """
        Login user and return access and refresh tokens.
        
        Args:
            email: User email
            password: Plain text password
            
        Returns:
            TokenResponse: Access and refresh tokens
            
        Raises:
            UnauthorizedException: If credentials are invalid
        """
        user = await self.authenticate_user(email, password)
        
        # Create tokens
        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer"
        )
    
    async def refresh_access_token(self, refresh_token: str) -> str:
        """
        Refresh access token using refresh token.
        
        Args:
            refresh_token: JWT refresh token
            
        Returns:
            str: New access token
            
        Raises:
            UnauthorizedException: If refresh token is invalid
        """
        payload = decode_token(refresh_token)
        verify_token_type(payload, "refresh")
        
        user_id = payload.get("sub")
        if not user_id:
            raise UnauthorizedException("Invalid token payload")
        
        # Verify user still exists and is active
        user = await self.user_repo.get_by_id(UUID(user_id))
        if not user or not user.is_active:
            raise UnauthorizedException("User not found or inactive")
        
        # Create new access token
        access_token = create_access_token({"sub": str(user.id)})
        return access_token
    
    async def get_current_user(self, token: str) -> AdminUser:
        """
        Get current user from access token.
        
        Args:
            token: JWT access token
            
        Returns:
            AdminUser: Current user
            
        Raises:
            UnauthorizedException: If token is invalid
        """
        payload = decode_token(token)
        verify_token_type(payload, "access")
        
        user_id = payload.get("sub")
        if not user_id:
            raise UnauthorizedException("Invalid token payload")
        
        user = await self.user_repo.get_by_id(UUID(user_id))
        if not user:
            raise NotFoundException("User not found")
        
        if not user.is_active:
            raise UnauthorizedException("User is inactive")
        
        return user
