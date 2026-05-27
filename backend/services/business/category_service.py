"""Category business service."""

from typing import List, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.logger import logger
from backend.repositories.category_repository import CategoryRepository
from backend.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse


class CategoryService:
    """Handles category CRUD operations."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.category_repo = CategoryRepository(db)

    async def create_category(self, data: CategoryCreate) -> CategoryResponse:
        """Create a new category."""
        category = await self.category_repo.create(data.model_dump())
        logger.info("Category created: %s", category.name)
        return CategoryResponse.model_validate(category)

    async def get_category(self, category_id: int) -> CategoryResponse:
        """Get a category by ID."""
        category = await self.category_repo.get_by_id(category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
        return CategoryResponse.model_validate(category)

    async def get_categories(
        self, page: int = 1, page_size: int = 20, sort_by: str = "id", sort_order: str = "desc"
    ) -> Tuple[List[CategoryResponse], int]:
        """Get paginated list of categories."""
        categories, total = await self.category_repo.get_all(page, page_size, sort_by, sort_order)
        return [CategoryResponse.model_validate(c) for c in categories], total

    async def update_category(self, category_id: int, data: CategoryUpdate) -> CategoryResponse:
        """Update an existing category."""
        update_data = data.model_dump(exclude_unset=True)
        category = await self.category_repo.update(category_id, update_data)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
        logger.info("Category updated: id=%d", category_id)
        return CategoryResponse.model_validate(category)

    async def delete_category(self, category_id: int) -> bool:
        """Delete a category."""
        deleted = await self.category_repo.delete(category_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
        logger.info("Category deleted: id=%d", category_id)
        return True
