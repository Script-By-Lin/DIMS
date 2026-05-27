"""Category routes."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.controllers.category_controller import CategoryController
from backend.core.database import get_db
from backend.core.security import get_current_user
from backend.models.user import User
from backend.schemas.common import APIResponse
from backend.schemas.category import CategoryCreate, CategoryUpdate

router = APIRouter()


@router.get("", response_model=APIResponse)
async def list_categories(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    sort_by: str = Query("id"),
    sort_order: str = Query("desc"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get paginated list of categories."""
    return await CategoryController.get_categories(db, page, page_size, sort_by, sort_order)


@router.get("/{category_id}", response_model=APIResponse)
async def get_category(
    category_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get a single category by ID."""
    return await CategoryController.get_category(category_id, db)


@router.post("", response_model=APIResponse)
async def create_category(
    data: CategoryCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Create a new category."""
    return await CategoryController.create_category(data, db)


@router.put("/{category_id}", response_model=APIResponse)
async def update_category(
    category_id: int,
    data: CategoryUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Update a category."""
    return await CategoryController.update_category(category_id, data, db)


@router.delete("/{category_id}", response_model=APIResponse)
async def delete_category(
    category_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Delete a category."""
    return await CategoryController.delete_category(category_id, db)
