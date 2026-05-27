"""Stock movement repository with product, warehouse, and date-range queries."""

from datetime import datetime
from typing import List, Tuple

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.stock_movement import StockMovement
from backend.repositories.base_repository import BaseRepository


class StockMovementRepository(BaseRepository[StockMovement]):
    """Repository for StockMovement model with specialized queries."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(StockMovement, db)

    async def get_by_product(
        self, product_id: int, page: int = 1, page_size: int = 20
    ) -> Tuple[List[StockMovement], int]:
        """Get stock movements for a specific product.

        Args:
            product_id: The product ID to filter by.
            page: Page number.
            page_size: Items per page.

        Returns:
            Tuple of (movements list, total count).
        """
        filt = StockMovement.product_id == product_id

        count_q = select(func.count()).select_from(StockMovement).where(filt)
        total = (await self.db.execute(count_q)).scalar() or 0

        offset = (page - 1) * page_size
        query = (
            select(StockMovement)
            .where(filt)
            .order_by(StockMovement.created_at.desc())
            .offset(offset)
            .limit(page_size)
        )
        result = await self.db.execute(query)
        return list(result.scalars().all()), total

    async def get_by_warehouse(
        self, warehouse_id: int, page: int = 1, page_size: int = 20
    ) -> Tuple[List[StockMovement], int]:
        """Get stock movements for a specific warehouse.

        Args:
            warehouse_id: The warehouse ID to filter by.
            page: Page number.
            page_size: Items per page.

        Returns:
            Tuple of (movements list, total count).
        """
        filt = StockMovement.warehouse_id == warehouse_id

        count_q = select(func.count()).select_from(StockMovement).where(filt)
        total = (await self.db.execute(count_q)).scalar() or 0

        offset = (page - 1) * page_size
        query = (
            select(StockMovement)
            .where(filt)
            .order_by(StockMovement.created_at.desc())
            .offset(offset)
            .limit(page_size)
        )
        result = await self.db.execute(query)
        return list(result.scalars().all()), total

    async def get_by_date_range(
        self,
        start_date: datetime,
        end_date: datetime,
        page: int = 1,
        page_size: int = 20,
    ) -> Tuple[List[StockMovement], int]:
        """Get stock movements within a date range.

        Args:
            start_date: Start of the date range.
            end_date: End of the date range.
            page: Page number.
            page_size: Items per page.

        Returns:
            Tuple of (movements list, total count).
        """
        filt = StockMovement.created_at.between(start_date, end_date)

        count_q = select(func.count()).select_from(StockMovement).where(filt)
        total = (await self.db.execute(count_q)).scalar() or 0

        offset = (page - 1) * page_size
        query = (
            select(StockMovement)
            .where(filt)
            .order_by(StockMovement.created_at.desc())
            .offset(offset)
            .limit(page_size)
        )
        result = await self.db.execute(query)
        return list(result.scalars().all()), total

    async def get_recent(self, limit: int = 10) -> List[StockMovement]:
        """Get the most recent stock movements.

        Args:
            limit: Maximum number of records to return.

        Returns:
            List of recent stock movements.
        """
        query = (
            select(StockMovement)
            .order_by(StockMovement.created_at.desc())
            .limit(limit)
        )
        result = await self.db.execute(query)
        return list(result.scalars().all())
