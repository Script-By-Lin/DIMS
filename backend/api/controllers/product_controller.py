"""Product controller — thin wrapper calling ProductService."""

import math

from sqlalchemy.ext.asyncio import AsyncSession

from backend.schemas.common import APIResponse, PaginatedResponse
from backend.schemas.product import ProductCreate, ProductUpdate
from backend.services.business.product_service import ProductService


class ProductController:
    """Delegates product operations to ProductService."""

    @staticmethod
    async def create_product(data: ProductCreate, db: AsyncSession) -> APIResponse:
        """Create a new product."""
        service = ProductService(db)
        product = await service.create_product(data)
        return APIResponse.ok(product.model_dump())

    @staticmethod
    async def get_product(product_id: int, db: AsyncSession) -> APIResponse:
        """Get a single product by ID."""
        service = ProductService(db)
        product = await service.get_product(product_id)
        return APIResponse.ok(product.model_dump())

    @staticmethod
    async def get_products(
        db: AsyncSession,
        page: int = 1,
        page_size: int = 20,
        sort_by: str = "id",
        sort_order: str = "desc",
        search: str | None = None,
    ) -> APIResponse:
        """Get paginated list of products."""
        service = ProductService(db)
        products, total = await service.get_products(page, page_size, sort_by, sort_order, search)
        paginated = PaginatedResponse(
            items=[p.model_dump() for p in products],
            total=total,
            page=page,
            page_size=page_size,
            pages=math.ceil(total / page_size) if page_size else 0,
        )
        return APIResponse.ok(paginated.model_dump())

    @staticmethod
    async def update_product(product_id: int, data: ProductUpdate, db: AsyncSession) -> APIResponse:
        """Update a product."""
        service = ProductService(db)
        product = await service.update_product(product_id, data)
        return APIResponse.ok(product.model_dump())

    @staticmethod
    async def delete_product(product_id: int, db: AsyncSession) -> APIResponse:
        """Delete a product."""
        service = ProductService(db)
        await service.delete_product(product_id)
        return APIResponse.ok({"message": "Product deleted successfully"})
