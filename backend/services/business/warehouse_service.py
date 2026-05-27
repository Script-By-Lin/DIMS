"""Warehouse business service."""

from typing import List, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.logger import logger
from backend.repositories.warehouse_repository import WarehouseRepository
from backend.schemas.warehouse import WarehouseCreate, WarehouseUpdate, WarehouseResponse


class WarehouseService:
    """Handles warehouse CRUD operations."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.warehouse_repo = WarehouseRepository(db)

    async def create_warehouse(self, data: WarehouseCreate) -> WarehouseResponse:
        """Create a new warehouse."""
        warehouse = await self.warehouse_repo.create(data.model_dump())
        logger.info("Warehouse created: %s", warehouse.name)
        return WarehouseResponse.model_validate(warehouse)

    async def get_warehouse(self, warehouse_id: int) -> WarehouseResponse:
        """Get a warehouse by ID."""
        warehouse = await self.warehouse_repo.get_by_id(warehouse_id)
        if not warehouse:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Warehouse not found")
        return WarehouseResponse.model_validate(warehouse)

    async def get_warehouses(
        self, page: int = 1, page_size: int = 20, sort_by: str = "id", sort_order: str = "desc"
    ) -> Tuple[List[WarehouseResponse], int]:
        """Get paginated list of warehouses."""
        warehouses, total = await self.warehouse_repo.get_all(page, page_size, sort_by, sort_order)
        return [WarehouseResponse.model_validate(w) for w in warehouses], total

    async def update_warehouse(self, warehouse_id: int, data: WarehouseUpdate) -> WarehouseResponse:
        """Update an existing warehouse."""
        update_data = data.model_dump(exclude_unset=True)
        warehouse = await self.warehouse_repo.update(warehouse_id, update_data)
        if not warehouse:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Warehouse not found")
        logger.info("Warehouse updated: id=%d", warehouse_id)
        return WarehouseResponse.model_validate(warehouse)

    async def delete_warehouse(self, warehouse_id: int) -> bool:
        """Delete a warehouse."""
        deleted = await self.warehouse_repo.delete(warehouse_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Warehouse not found")
        logger.info("Warehouse deleted: id=%d", warehouse_id)
        return True
