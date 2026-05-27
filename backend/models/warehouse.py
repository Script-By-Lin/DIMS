"""Warehouse SQLAlchemy model."""

from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import BaseModel


class Warehouse(BaseModel):
    """Warehouse/storage location model.

    Attributes:
        name: Warehouse name.
        location: Physical location description.
        capacity: Maximum storage capacity.
        stock_movements: Relationship to stock movements in this warehouse.
    """

    __tablename__ = "warehouses"

    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    location: Mapped[str | None] = mapped_column(Text, nullable=True)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    # Relationships
    stock_movements = relationship("StockMovement", back_populates="warehouse", lazy="selectin")
