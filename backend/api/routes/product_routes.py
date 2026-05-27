"""Product routes."""

from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.controllers.product_controller import ProductController
from backend.core.database import get_db
from backend.core.security import get_current_user
from backend.models.user import User
from backend.schemas.common import APIResponse
from backend.schemas.product import ProductCreate, ProductUpdate

router = APIRouter()


@router.get("", response_model=APIResponse)
async def list_products(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    sort_by: str = Query("id"),
    sort_order: str = Query("desc"),
    search: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get paginated list of products with optional search."""
    return await ProductController.get_products(db, page, page_size, sort_by, sort_order, search)


@router.get("/{product_id}", response_model=APIResponse)
async def get_product(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get a single product by ID."""
    return await ProductController.get_product(product_id, db)


@router.post("", response_model=APIResponse)
async def create_product(
    data: ProductCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Create a new product."""
    return await ProductController.create_product(data, db)


@router.put("/{product_id}", response_model=APIResponse)
async def update_product(
    product_id: int,
    data: ProductUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Update an existing product."""
    return await ProductController.update_product(product_id, data, db)


@router.delete("/{product_id}", response_model=APIResponse)
async def delete_product(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Delete a product."""
    return await ProductController.delete_product(product_id, db)
