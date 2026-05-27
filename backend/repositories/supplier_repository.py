"""Supplier repository."""

from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.supplier import Supplier
from backend.repositories.base_repository import BaseRepository


class SupplierRepository(BaseRepository[Supplier]):
    """Repository for Supplier model."""

    def __init__(self, db: AsyncSession) -> None:
        super().__init__(Supplier, db)
