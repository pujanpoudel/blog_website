"""AdminUser Pydantic schemas."""
from datetime import datetime
from typing import Optional, Dict, Any
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class AdminUserBase(BaseModel):
    """Base schema for AdminUser."""
    email: EmailStr
    full_name: str = Field(..., min_length=1, max_length=255)


class AdminUserCreate(AdminUserBase):
    """Schema for creating a new admin user."""
    password: str = Field(..., min_length=8, max_length=100)
    role: str = Field(default="admin", max_length=50)


class AdminUserUpdate(BaseModel):
    """Schema for updating an admin user."""
    full_name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=8, max_length=100)
    is_active: Optional[bool] = None
    role: Optional[str] = Field(None, max_length=50)


class AdminUserResponse(AdminUserBase):
    """Schema for admin user response."""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
    extra_metadata: Dict[str, Any] = Field(default_factory=dict)


class AdminUserInDB(AdminUserResponse):
    """Schema for admin user in database (includes password hash)."""
    hashed_password: str
