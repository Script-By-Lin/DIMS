"""User routes."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.controllers.user_controller import UserController
from backend.core.database import get_db
from backend.core.security import get_current_user
from backend.models.user import User
from backend.schemas.common import APIResponse
from backend.schemas.user import UserCreate, UserUpdate

router = APIRouter()


@router.get("", response_model=APIResponse)
async def list_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    sort_by: str = Query("id"),
    sort_order: str = Query("desc"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get paginated list of users."""
    return await UserController.get_users(db, page, page_size, sort_by, sort_order)


@router.get("/{user_id}", response_model=APIResponse)
async def get_user(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Get a single user by ID."""
    return await UserController.get_user(user_id, db)


@router.post("", response_model=APIResponse)
async def create_user(
    data: UserCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Create a new user."""
    return await UserController.create_user(data, db)


@router.put("/{user_id}", response_model=APIResponse)
async def update_user(
    user_id: int,
    data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Update an existing user."""
    return await UserController.update_user(user_id, data, db)


@router.delete("/{user_id}", response_model=APIResponse)
async def delete_user(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Delete a user."""
    return await UserController.delete_user(user_id, db)
