"""Product business service."""

from typing import List, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.logger import logger
from backend.repositories.product_repository import ProductRepository
from backend.schemas.product import ProductCreate, ProductUpdate, ProductResponse


class ProductService:
    """Handles product CRUD and stock-level checks."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.product_repo = ProductRepository(db)

    async def create_product(self, data: ProductCreate) -> ProductResponse:
        """Create a new product.

        Args:
            data: Product creation data.

        Returns:
            ProductResponse.

        Raises:
            HTTPException: If SKU already exists.
        """
        existing = await self.product_repo.get_by_sku(data.sku)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Product with SKU '{data.sku}' already exists",
            )
        product = await self.product_repo.create(data.model_dump())
        logger.info("Product created: %s", product.sku)
        return ProductResponse.model_validate(product)

    async def get_product(self, product_id: int) -> ProductResponse:
        """Get a product by ID.

        Args:
            product_id: Product primary key.

        Returns:
            ProductResponse.

        Raises:
            HTTPException: If not found.
        """
        product = await self.product_repo.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found",
            )
        return ProductResponse.model_validate(product)

    async def get_products(
        self,
        page: int = 1,
        page_size: int = 20,
        sort_by: str = "id",
        sort_order: str = "desc",
        search: str | None = None,
    ) -> Tuple[List[ProductResponse], int]:
        """Get paginated list of products with optional search.

        Args:
            page: Page number.
            page_size: Items per page.
            sort_by: Sort field.
            sort_order: Sort direction.
            search: Optional search query.

        Returns:
            Tuple of (list of ProductResponse, total count).
        """
        if search:
            products, total = await self.product_repo.search_products(search, page, page_size)
        else:
            products, total = await self.product_repo.get_all(page, page_size, sort_by, sort_order)
        return [ProductResponse.model_validate(p) for p in products], total

    async def update_product(self, product_id: int, data: ProductUpdate) -> ProductResponse:
        """Update an existing product.

        Args:
            product_id: Product primary key.
            data: Fields to update.

        Returns:
            Updated ProductResponse.

        Raises:
            HTTPException: If not found.
        """
        update_data = data.model_dump(exclude_unset=True)
        product = await self.product_repo.update(product_id, update_data)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found",
            )
        logger.info("Product updated: id=%d", product_id)
        return ProductResponse.model_validate(product)

    async def delete_product(self, product_id: int) -> bool:
        """Delete a product.

        Args:
            product_id: Product primary key.

        Returns:
            True if deleted.

        Raises:
            HTTPException: If not found.
        """
        deleted = await self.product_repo.delete(product_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found",
            )
        logger.info("Product deleted: id=%d", product_id)
        return True

    async def get_low_stock_products(self) -> List[ProductResponse]:
        """Get products at or below reorder level.

        Returns:
            List of low-stock ProductResponse items.
        """
        products = await self.product_repo.get_low_stock()
        return [ProductResponse.model_validate(p) for p in products]
