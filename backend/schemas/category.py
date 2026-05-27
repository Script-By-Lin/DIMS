"""Category schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class CategoryCreate(BaseModel):
    """Schema for creating a new category."""
    name: str = Field(..., min_length=1, description="Category name")
    description: Optional[str] = None


class CategoryUpdate(BaseModel):
    """Schema for updating an existing category. All fields optional."""
    name: Optional[str] = None
    description: Optional[str] = None


class CategoryResponse(BaseModel):
    """Schema for category data returned to the client."""
    id: int
    name: str
    description: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
