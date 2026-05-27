"""Supplier business service."""

from typing import List, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.logger import logger
from backend.repositories.supplier_repository import SupplierRepository
from backend.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierResponse


class SupplierService:
    """Handles supplier CRUD operations."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.supplier_repo = SupplierRepository(db)

    async def create_supplier(self, data: SupplierCreate) -> SupplierResponse:
        """Create a new supplier."""
        supplier = await self.supplier_repo.create(data.model_dump())
        logger.info("Supplier created: %s", supplier.name)
        return SupplierResponse.model_validate(supplier)

    async def get_supplier(self, supplier_id: int) -> SupplierResponse:
        """Get a supplier by ID."""
        supplier = await self.supplier_repo.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found")
        return SupplierResponse.model_validate(supplier)

    async def get_suppliers(
        self, page: int = 1, page_size: int = 20, sort_by: str = "id", sort_order: str = "desc"
    ) -> Tuple[List[SupplierResponse], int]:
        """Get paginated list of suppliers."""
        suppliers, total = await self.supplier_repo.get_all(page, page_size, sort_by, sort_order)
        return [SupplierResponse.model_validate(s) for s in suppliers], total

    async def update_supplier(self, supplier_id: int, data: SupplierUpdate) -> SupplierResponse:
        """Update an existing supplier."""
        update_data = data.model_dump(exclude_unset=True)
        supplier = await self.supplier_repo.update(supplier_id, update_data)
        if not supplier:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found")
        logger.info("Supplier updated: id=%d", supplier_id)
        return SupplierResponse.model_validate(supplier)

    async def delete_supplier(self, supplier_id: int) -> bool:
        """Delete a supplier."""
        deleted = await self.supplier_repo.delete(supplier_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Supplier not found")
        logger.info("Supplier deleted: id=%d", supplier_id)
        return True
