"""Category controller — thin wrapper calling CategoryService."""

import math

from sqlalchemy.ext.asyncio import AsyncSession

from backend.schemas.common import APIResponse, PaginatedResponse
from backend.schemas.category import CategoryCreate, CategoryUpdate
from backend.services.business.category_service import CategoryService


class CategoryController:
    """Delegates category operations to CategoryService."""

    @staticmethod
    async def create_category(data: CategoryCreate, db: AsyncSession) -> APIResponse:
        """Create a new category."""
        service = CategoryService(db)
        category = await service.create_category(data)
        return APIResponse.ok(category.model_dump())

    @staticmethod
    async def get_category(category_id: int, db: AsyncSession) -> APIResponse:
        """Get a single category by ID."""
        service = CategoryService(db)
        category = await service.get_category(category_id)
        return APIResponse.ok(category.model_dump())

    @staticmethod
    async def get_categories(
        db: AsyncSession,
        page: int = 1,
        page_size: int = 20,
        sort_by: str = "id",
        sort_order: str = "desc",
    ) -> APIResponse:
        """Get paginated list of categories."""
        service = CategoryService(db)
        categories, total = await service.get_categories(page, page_size, sort_by, sort_order)
        paginated = PaginatedResponse(
            items=[c.model_dump() for c in categories],
            total=total,
            page=page,
            page_size=page_size,
            pages=math.ceil(total / page_size) if page_size else 0,
        )
        return APIResponse.ok(paginated.model_dump())

    @staticmethod
    async def update_category(category_id: int, data: CategoryUpdate, db: AsyncSession) -> APIResponse:
        """Update a category."""
        service = CategoryService(db)
        category = await service.update_category(category_id, data)
        return APIResponse.ok(category.model_dump())

    @staticmethod
    async def delete_category(category_id: int, db: AsyncSession) -> APIResponse:
        """Delete a category."""
        service = CategoryService(db)
        await service.delete_category(category_id)
        return APIResponse.ok({"message": "Category deleted successfully"})
