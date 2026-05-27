"""Warehouse repository."""

from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.warehouse import Warehouse
from backend.repositories.base_repository import BaseRepository


class WarehouseRepository(BaseRepository[Warehouse]):
    """Repository for Warehouse model."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Warehouse, db)
