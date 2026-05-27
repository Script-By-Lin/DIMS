"""Stock movement controller — thin wrapper calling InventoryService."""

import math
from datetime import datetime
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.user import User
from backend.schemas.common import APIResponse, PaginatedResponse
from backend.schemas.stock_movement import StockMovementCreate
from backend.services.business.inventory_service import InventoryService


class StockMovementController:
    """Delegates stock movement operations to InventoryService."""

    @staticmethod
    async def create_movement(
        data: StockMovementCreate, current_user: User, db: AsyncSession
    ) -> APIResponse:
        """Record a stock movement."""
        service = InventoryService(db)
        movement = await service.record_movement(data, current_user.id)
        return APIResponse.ok(movement.model_dump())

    @staticmethod
    async def get_movements(
        db: AsyncSession,
        product_id: Optional[int] = None,
        warehouse_id: Optional[int] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        page: int = 1,
        page_size: int = 20,
    ) -> APIResponse:
        """Get filtered and paginated movement history."""
        service = InventoryService(db)
        movements, total = await service.get_movement_history(
            product_id=product_id,
            warehouse_id=warehouse_id,
            start_date=start_date,
            end_date=end_date,
            page=page,
            page_size=page_size,
        )
        paginated = PaginatedResponse(
            items=[m.model_dump() for m in movements],
            total=total,
            page=page,
            page_size=page_size,
            pages=math.ceil(total / page_size) if page_size else 0,
        )
        return APIResponse.ok(paginated.model_dump())
