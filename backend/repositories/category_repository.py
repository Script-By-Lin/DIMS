"""Category repository."""

from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.category import Category
from backend.repositories.base_repository import BaseRepository


class CategoryRepository(BaseRepository[Category]):
    """Repository for Category model."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Category, db)
