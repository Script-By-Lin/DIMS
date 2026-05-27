"""Supplier controller — thin wrapper calling SupplierService."""

import math

from sqlalchemy.ext.asyncio import AsyncSession

from backend.schemas.common import APIResponse, PaginatedResponse
from backend.schemas.supplier import SupplierCreate, SupplierUpdate
from backend.services.business.supplier_service import SupplierService


class SupplierController:
    """Delegates supplier operations to SupplierService."""

    @staticmethod
    async def create_supplier(data: SupplierCreate, db: AsyncSession) -> APIResponse:
        """Create a new supplier."""
        service = SupplierService(db)
        supplier = await service.create_supplier(data)
        return APIResponse.ok(supplier.model_dump())

    @staticmethod
    async def get_supplier(supplier_id: int, db: AsyncSession) -> APIResponse:
        """Get a single supplier by ID."""
        service = SupplierService(db)
        supplier = await service.get_supplier(supplier_id)
        return APIResponse.ok(supplier.model_dump())

    @staticmethod
    async def get_suppliers(
        db: AsyncSession,
        page: int = 1,
        page_size: int = 20,
        sort_by: str = "id",
        sort_order: str = "desc",
    ) -> APIResponse:
        """Get paginated list of suppliers."""
        service = SupplierService(db)
        suppliers, total = await service.get_suppliers(page, page_size, sort_by, sort_order)
        paginated = PaginatedResponse(
            items=[s.model_dump() for s in suppliers],
            total=total,
            page=page,
            page_size=page_size,
            pages=math.ceil(total / page_size) if page_size else 0,
        )
        return APIResponse.ok(paginated.model_dump())

    @staticmethod
    async def update_supplier(supplier_id: int, data: SupplierUpdate, db: AsyncSession) -> APIResponse:
        """Update a supplier."""
        service = SupplierService(db)
        supplier = await service.update_supplier(supplier_id, data)
        return APIResponse.ok(supplier.model_dump())

    @staticmethod
    async def delete_supplier(supplier_id: int, db: AsyncSession) -> APIResponse:
        """Delete a supplier."""
        service = SupplierService(db)
        await service.delete_supplier(supplier_id)
        return APIResponse.ok({"message": "Supplier deleted successfully"})
