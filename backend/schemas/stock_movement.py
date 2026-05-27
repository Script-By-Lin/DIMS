"""Stock movement schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class StockMovementCreate(BaseModel):
    """Schema for recording a stock movement.

    Attributes:
        product_id: Product being moved.
        warehouse_id: Warehouse where movement occurs.
        movement_type: 'IN' or 'OUT'.
        quantity: Number of units.
        reference: External reference (e.g. PO number).
        notes: Optional notes.
    """
    product_id: int = Field(..., description="Product ID")
    warehouse_id: int = Field(..., description="Warehouse ID")
    movement_type: str = Field(..., pattern="^(IN|OUT)$", description="IN or OUT")
    quantity: int = Field(..., gt=0, description="Quantity (positive)")
    reference: Optional[str] = None
    notes: Optional[str] = None


class StockMovementResponse(BaseModel):
    """Schema for stock movement data returned to the client."""
    id: int
    product_id: int
    warehouse_id: int
    movement_type: str
    quantity: int
    reference: Optional[str] = None
    notes: Optional[str] = None
    created_by: Optional[int] = None
    created_at: datetime

    model_config = {"from_attributes": True}
