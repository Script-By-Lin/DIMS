"""Supplier routes."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.controllers.supplier_controller import SupplierController
from backend.core.database import get_db
from backend.core.security import get_current_user
from backend.models.user import User
from backend.schemas.common import APIResponse
from backend.schemas.supplier import SupplierCreate, SupplierUpdate

router = APIRouter()


@router.get("", response_model=APIResponse)
async def list_suppliers(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    sort_by: str = Query("id"),
    sort_order: str = Query("desc"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get paginated list of suppliers."""
    return await SupplierController.get_suppliers(db, page, page_size, sort_by, sort_order)


@router.get("/{supplier_id}", response_model=APIResponse)
async def get_supplier(
    supplier_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get a single supplier by ID."""
    return await SupplierController.get_supplier(supplier_id, db)


@router.post("", response_model=APIResponse)
async def create_supplier(
    data: SupplierCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Create a new supplier."""
    return await SupplierController.create_supplier(data, db)


@router.put("/{supplier_id}", response_model=APIResponse)
async def update_supplier(
    supplier_id: int,
    data: SupplierUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Update a supplier."""
    return await SupplierController.update_supplier(supplier_id, data, db)


@router.delete("/{supplier_id}", response_model=APIResponse)
async def delete_supplier(
    supplier_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Delete a supplier."""
    return await SupplierController.delete_supplier(supplier_id, db)
