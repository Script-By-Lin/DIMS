"""Inventory business service — stock movements, reports, alerts."""

from datetime import datetime
from typing import Any, Dict, List, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.logger import logger
from backend.models.stock_movement import MovementType
from backend.repositories.product_repository import ProductRepository
from backend.repositories.stock_movement_repository import StockMovementRepository
from backend.schemas.stock_movement import StockMovementCreate, StockMovementResponse
from backend.schemas.product import ProductResponse


class InventoryService:
    """Handles stock movements, reporting, and low-stock alerts."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.movement_repo = StockMovementRepository(db)
        self.product_repo = ProductRepository(db)

    async def record_movement(
        self, data: StockMovementCreate, user_id: int
    ) -> StockMovementResponse:
        """Record a stock movement and update product quantity.

        Args:
            data: Movement data (product, warehouse, type, quantity).
            user_id: The user recording the movement.

        Returns:
            StockMovementResponse.

        Raises:
            HTTPException: If product not found or insufficient stock for OUT.
        """
        product = await self.product_repo.get_by_id(data.product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found",
            )

        # Validate stock for OUT movements
        if data.movement_type == "OUT":
            if product.quantity < data.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock. Available: {product.quantity}, Requested: {data.quantity}",
                )

        # Update product quantity
        if data.movement_type == "IN":
            new_qty = product.quantity + data.quantity
        else:
            new_qty = product.quantity - data.quantity

        await self.product_repo.update(product.id, {"quantity": new_qty})

        # Create movement record
        movement_data = data.model_dump()
        movement_data["created_by"] = user_id
        movement = await self.movement_repo.create(movement_data)

        logger.info(
            "Stock movement recorded: product_id=%d, type=%s, qty=%d, by_user=%d",
            data.product_id,
            data.movement_type,
            data.quantity,
            user_id,
        )
        return StockMovementResponse.model_validate(movement)

    async def get_stock_report(self) -> Dict[str, Any]:
        """Generate a stock summary report.

        Returns:
            Dict with total products, total value, low stock count, etc.
        """
        all_products, total_count = await self.product_repo.get_all(
            page=1, page_size=10000
        )
        low_stock = await self.product_repo.get_low_stock()

        total_value = sum(
            float(p.unit_price) * p.quantity for p in all_products
        )
        total_items = sum(p.quantity for p in all_products)

        return {
            "total_products": total_count,
            "total_items_in_stock": total_items,
            "total_inventory_value": round(total_value, 2),
            "low_stock_count": len(low_stock),
        }

    async def get_low_stock_alerts(self) -> List[ProductResponse]:
        """Get all products at or below reorder level.

        Returns:
            List of low-stock ProductResponse items.
        """
        products = await self.product_repo.get_low_stock()
        return [ProductResponse.model_validate(p) for p in products]

    async def get_movement_history(
        self,
        product_id: int | None = None,
        warehouse_id: int | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> Tuple[List[StockMovementResponse], int]:
        """Get filtered movement history.

        Args:
            product_id: Optional product filter.
            warehouse_id: Optional warehouse filter.
            start_date: Optional start date filter.
            end_date: Optional end date filter.
            page: Page number.
            page_size: Items per page.

        Returns:
            Tuple of (list of StockMovementResponse, total count).
        """
        if product_id:
            movements, total = await self.movement_repo.get_by_product(
                product_id, page, page_size
            )
        elif warehouse_id:
            movements, total = await self.movement_repo.get_by_warehouse(
                warehouse_id, page, page_size
            )
        elif start_date and end_date:
            movements, total = await self.movement_repo.get_by_date_range(
                start_date, end_date, page, page_size
            )
        else:
            movements, total = await self.movement_repo.get_all(
                page, page_size, sort_by="created_at", sort_order="desc"
            )

        return [StockMovementResponse.model_validate(m) for m in movements], total

    async def get_recent_movements(self, limit: int = 10) -> List[StockMovementResponse]:
        """Get the most recent stock movements.

        Args:
            limit: Maximum number of movements.

        Returns:
            List of StockMovementResponse.
        """
        movements = await self.movement_repo.get_recent(limit)
        return [StockMovementResponse.model_validate(m) for m in movements]
