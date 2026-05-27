"""Generic base repository with common CRUD operations."""

from typing import Any, Dict, Generic, List, Optional, Tuple, Type, TypeVar

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.database import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    """Generic async repository providing standard CRUD operations.

    Type Parameters:
        ModelType: The SQLAlchemy model class this repository manages.
    """

    def __init__(self, model: Type[ModelType], db: AsyncSession) -> None:
        """Initialize repository with model class and database session.

        Args:
            model: The SQLAlchemy model class.
            db: Async database session.
        """
        self.model = model
        self.db = db

    async def create(self, data: Dict[str, Any]) -> ModelType:
        """Create a new record.

        Args:
            data: Dictionary of field names and values.

        Returns:
            The created model instance.
        """
        instance = self.model(**data)
        self.db.add(instance)
        await self.db.flush()
        await self.db.refresh(instance)
        return instance

    async def get_by_id(self, record_id: int) -> Optional[ModelType]:
        """Get a record by its primary key.

        Args:
            record_id: The primary key value.

        Returns:
            The model instance if found, else None.
        """
        result = await self.db.execute(
            select(self.model).where(self.model.id == record_id)
        )
        return result.scalar_one_or_none()

    async def get_all(
        self,
        page: int = 1,
        page_size: int = 20,
        sort_by: str = "id",
        sort_order: str = "desc",
    ) -> Tuple[List[ModelType], int]:
        """Get paginated list of records.

        Args:
            page: Page number (1-indexed).
            page_size: Number of items per page.
            sort_by: Column name to sort by.
            sort_order: 'asc' or 'desc'.

        Returns:
            Tuple of (list of model instances, total count).
        """
        # Count total
        count_query = select(func.count()).select_from(self.model)
        total_result = await self.db.execute(count_query)
        total = total_result.scalar() or 0

        # Build query
        query = select(self.model)

        # Apply sorting
        sort_column = getattr(self.model, sort_by, self.model.id)
        if sort_order.lower() == "asc":
            query = query.order_by(sort_column.asc())
        else:
            query = query.order_by(sort_column.desc())

        # Apply pagination
        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)

        result = await self.db.execute(query)
        items = list(result.scalars().all())

        return items, total

    async def update(self, record_id: int, data: Dict[str, Any]) -> Optional[ModelType]:
        """Update an existing record.

        Args:
            record_id: The primary key of the record to update.
            data: Dictionary of field names and new values.

        Returns:
            The updated model instance if found, else None.
        """
        instance = await self.get_by_id(record_id)
        if instance is None:
            return None

        for key, value in data.items():
            if value is not None and hasattr(instance, key):
                setattr(instance, key, value)

        await self.db.flush()
        await self.db.refresh(instance)
        return instance

    async def delete(self, record_id: int) -> bool:
        """Delete a record by its primary key.

        Args:
            record_id: The primary key of the record to delete.

        Returns:
            True if the record was deleted, False if not found.
        """
        instance = await self.get_by_id(record_id)
        if instance is None:
            return False

        await self.db.delete(instance)
        await self.db.flush()
        return True
