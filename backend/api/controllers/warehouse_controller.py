"""Warehouse controller — thin wrapper calling WarehouseService."""

import math

from sqlalchemy.ext.asyncio import AsyncSession

from backend.schemas.common import APIResponse, PaginatedResponse
from backend.schemas.warehouse import WarehouseCreate, WarehouseUpdate
from backend.services.business.warehouse_service import WarehouseService


class WarehouseController:
    """Delegates warehouse operations to WarehouseService."""

    @staticmethod
    async def create_warehouse(data: WarehouseCreate, db: AsyncSession) -> APIResponse:
        """Create a new warehouse."""
        service = WarehouseService(db)
        warehouse = await service.create_warehouse(data)
        return APIResponse.ok(warehouse.model_dump())

    @staticmethod
    async def get_warehouse(warehouse_id: int, db: AsyncSession) -> APIResponse:
        """Get a single warehouse by ID."""
        service = WarehouseService(db)
        warehouse = await service.get_warehouse(warehouse_id)
        return APIResponse.ok(warehouse.model_dump())

    @staticmethod
    async def get_warehouses(
        db: AsyncSession,
        page: int = 1,
        page_size: int = 20,
        sort_by: str = "id",
        sort_order: str = "desc",
    ) -> APIResponse:
        """Get paginated list of warehouses."""
        service = WarehouseService(db)
        warehouses, total = await service.get_warehouses(page, page_size, sort_by, sort_order)
        paginated = PaginatedResponse(
            items=[w.model_dump() for w in warehouses],
            total=total,
            page=page,
            page_size=page_size,
            pages=math.ceil(total / page_size) if page_size else 0,
        )
        return APIResponse.ok(paginated.model_dump())

    @staticmethod
    async def update_warehouse(warehouse_id: int, data: WarehouseUpdate, db: AsyncSession) -> APIResponse:
        """Update a warehouse."""
        service = WarehouseService(db)
        warehouse = await service.update_warehouse(warehouse_id, data)
        return APIResponse.ok(warehouse.model_dump())

    @staticmethod
    async def delete_warehouse(warehouse_id: int, db: AsyncSession) -> APIResponse:
        """Delete a warehouse."""
        service = WarehouseService(db)
        await service.delete_warehouse(warehouse_id)
        return APIResponse.ok({"message": "Warehouse deleted successfully"})
