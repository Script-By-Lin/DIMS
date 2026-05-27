"""User schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    """Schema for creating a new user.

    Attributes:
        email: User email address.
        password: Plain-text password (min 6 chars).
        full_name: User display name.
        role: User role (default: staff).
    """
    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password")
    full_name: str = Field(..., min_length=1, description="Full name")
    role: str = Field(default="staff", description="User role")


class UserUpdate(BaseModel):
    """Schema for updating an existing user.

    All fields are optional — only provided fields are updated.
    """
    email: Optional[str] = None
    full_name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None


class UserResponse(BaseModel):
    """Schema for user data returned to the client.

    Attributes:
        id: User primary key.
        email: Email address.
        full_name: Display name.
        role: User role.
        is_active: Account status.
        created_at: Account creation timestamp.
        updated_at: Last update timestamp.
    """
    id: int
    email: str
    full_name: str
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
