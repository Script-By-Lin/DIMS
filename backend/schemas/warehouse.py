"""Warehouse schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class WarehouseCreate(BaseModel):
    """Schema for creating a new warehouse."""
    name: str = Field(..., min_length=1, description="Warehouse name")
    location: Optional[str] = None
    capacity: int = Field(default=0, ge=0, description="Storage capacity")


class WarehouseUpdate(BaseModel):
    """Schema for updating an existing warehouse. All fields optional."""
    name: Optional[str] = None
    location: Optional[str] = None
    capacity: Optional[int] = None


class WarehouseResponse(BaseModel):
    """Schema for warehouse data returned to the client."""
    id: int
    name: str
    location: Optional[str] = None
    capacity: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
