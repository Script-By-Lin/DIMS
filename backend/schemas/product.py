"""Product schemas."""

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    """Schema for creating a new product.

    Attributes:
        sku: Unique stock-keeping unit.
        name: Product name.
        description: Optional description.
        category_id: FK to category.
        supplier_id: FK to supplier.
        unit_price: Price per unit.
        quantity: Initial stock quantity.
        reorder_level: Low-stock threshold.
    """
    sku: str = Field(..., min_length=1, description="SKU code")
    name: str = Field(..., min_length=1, description="Product name")
    description: Optional[str] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    unit_price: Decimal = Field(default=Decimal("0.00"), ge=0)
    quantity: int = Field(default=0, ge=0)
    reorder_level: int = Field(default=10, ge=0)


class ProductUpdate(BaseModel):
    """Schema for updating an existing product. All fields optional."""
    sku: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    unit_price: Optional[Decimal] = None
    quantity: Optional[int] = None
    reorder_level: Optional[int] = None


class ProductResponse(BaseModel):
    """Schema for product data returned to the client."""
    id: int
    sku: str
    name: str
    description: Optional[str] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    unit_price: Decimal
    quantity: int
    reorder_level: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
