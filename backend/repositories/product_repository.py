"""Product repository with SKU lookup, low-stock, and search."""

from typing import List, Optional, Tuple

from sqlalchemy import or_, select, func
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.product import Product
from backend.repositories.base_repository import BaseRepository


class ProductRepository(BaseRepository[Product]):
    """Repository for Product model with specialized queries."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Product, db)

    async def get_by_sku(self, sku: str) -> Optional[Product]:
        """Get a product by its SKU code.

        Args:
            sku: The SKU string.

        Returns:
            The Product if found, else None.
        """
        result = await self.db.execute(
            select(Product).where(Product.sku == sku)
        )
        return result.scalar_one_or_none()

    async def get_low_stock(self) -> List[Product]:
        """Get all products where quantity is at or below reorder level.

        Returns:
            List of low-stock products.
        """
        result = await self.db.execute(
            select(Product).where(Product.quantity <= Product.reorder_level)
        )
        return list(result.scalars().all())

    async def search_products(
        self,
        search: str,
        page: int = 1,
        page_size: int = 20,
    ) -> Tuple[List[Product], int]:
        """Search products by name, SKU, or description.

        Args:
            search: Search query string.
            page: Page number (1-indexed).
            page_size: Items per page.

        Returns:
            Tuple of (matching products list, total count).
        """
        search_filter = or_(
            Product.name.ilike(f"%{search}%"),
            Product.sku.ilike(f"%{search}%"),
            Product.description.ilike(f"%{search}%"),
        )

        # Count
        count_q = select(func.count()).select_from(Product).where(search_filter)
        total = (await self.db.execute(count_q)).scalar() or 0

        # Fetch
        offset = (page - 1) * page_size
        query = (
            select(Product)
            .where(search_filter)
            .order_by(Product.name.asc())
            .offset(offset)
            .limit(page_size)
        )
        result = await self.db.execute(query)
        items = list(result.scalars().all())

        return items, total
