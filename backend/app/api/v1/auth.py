"""Authentication API routes."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.services.auth_service import AuthService
from app.schemas.auth import LoginRequest, TokenResponse, RefreshTokenRequest, AccessTokenResponse
from app.schemas.admin_user import AdminUserResponse
from app.models.admin_user import AdminUser
from app.api.deps import get_current_user
from app.core.exceptions import UnauthorizedException

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
async def login(
    login_data: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Login with email and password.
    
    Returns access and refresh tokens.
    """
    try:
        auth_service = AuthService(db)
        tokens = await auth_service.login(login_data.email, login_data.password)
        return tokens
    except UnauthorizedException as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e.message)
        )


@router.post("/refresh", response_model=AccessTokenResponse)
async def refresh_token(
    refresh_data: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Refresh access token using refresh token.
    
    Returns new access token.
    """
    try:
        auth_service = AuthService(db)
        access_token = await auth_service.refresh_access_token(refresh_data.refresh_token)
        return AccessTokenResponse(access_token=access_token, token_type="bearer")
    except UnauthorizedException as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e.message)
        )


@router.get("/me", response_model=AdminUserResponse)
async def get_current_user_profile(
    current_user: AdminUser = Depends(get_current_user)
):
    """
    Get current user profile.
    
    Requires authentication.
    """
    return current_user


@router.post("/logout")
async def logout():
    """
    Logout current user.
    
    Note: With JWT, logout is typically handled client-side by discarding tokens.
    This endpoint exists for API completeness.
    """
    return {"message": "Logged out successfully"}
