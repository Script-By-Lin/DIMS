"""Dashboard controller — stats, low stock alerts, recent movements."""

from sqlalchemy.ext.asyncio import AsyncSession

from backend.schemas.common import APIResponse
from backend.services.business.inventory_service import InventoryService
from backend.services.business.product_service import ProductService


class DashboardController:
    """Provides dashboard summary endpoints."""

    @staticmethod
    async def get_stats(db: AsyncSession) -> APIResponse:
        """Get inventory statistics summary."""
        service = InventoryService(db)
        report = await service.get_stock_report()
        return APIResponse.ok(report)

    @staticmethod
    async def get_low_stock(db: AsyncSession) -> APIResponse:
        """Get low-stock product alerts."""
        service = InventoryService(db)
        alerts = await service.get_low_stock_alerts()
        return APIResponse.ok([a.model_dump() for a in alerts])

    @staticmethod
    async def get_recent_movements(db: AsyncSession, limit: int = 10) -> APIResponse:
        """Get recent stock movements."""
        service = InventoryService(db)
        movements = await service.get_recent_movements(limit)
        return APIResponse.ok([m.model_dump() for m in movements])
