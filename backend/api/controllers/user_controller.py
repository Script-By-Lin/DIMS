"""User controller — thin wrapper calling UserService."""

import math

from sqlalchemy.ext.asyncio import AsyncSession

from backend.schemas.common import APIResponse, PaginatedResponse
from backend.schemas.user import UserCreate, UserUpdate
from backend.services.business.user_service import UserService


class UserController:
    """Delegates user operations to UserService."""

    @staticmethod
    async def create_user(data: UserCreate, db: AsyncSession) -> APIResponse:
        """Create a new user."""
        service = UserService(db)
        user = await service.create_user(data)
        return APIResponse.ok(user.model_dump())

    @staticmethod
    async def get_user(user_id: int, db: AsyncSession) -> APIResponse:
        """Get a single user by ID."""
        service = UserService(db)
        user = await service.get_user(user_id)
        return APIResponse.ok(user.model_dump())

    @staticmethod
    async def get_users(
        db: AsyncSession,
        page: int = 1,
        page_size: int = 20,
        sort_by: str = "id",
        sort_order: str = "desc",
    ) -> APIResponse:
        """Get paginated list of users."""
        service = UserService(db)
        users, total = await service.get_users(page, page_size, sort_by, sort_order)
        paginated = PaginatedResponse(
            items=[u.model_dump() for u in users],
            total=total,
            page=page,
            page_size=page_size,
            pages=math.ceil(total / page_size) if page_size else 0,
        )
        return APIResponse.ok(paginated.model_dump())

    @staticmethod
    async def update_user(user_id: int, data: UserUpdate, db: AsyncSession) -> APIResponse:
        """Update a user."""
        service = UserService(db)
        user = await service.update_user(user_id, data)
        return APIResponse.ok(user.model_dump())

    @staticmethod
    async def delete_user(user_id: int, db: AsyncSession) -> APIResponse:
        """Delete a user."""
        service = UserService(db)
        await service.delete_user(user_id)
        return APIResponse.ok({"message": "User deleted successfully"})
