"""StockMovement SQLAlchemy model."""

import enum
from datetime import datetime, timezone

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.core.database import Base


class MovementType(str, enum.Enum):
    """Stock movement direction."""
    IN = "IN"
    OUT = "OUT"


class StockMovement(Base):
    """Stock movement record tracking inventory in/out.

    Attributes:
        product_id: FK to the product.
        warehouse_id: FK to the warehouse.
        movement_type: IN or OUT enum.
        quantity: Number of units moved.
        reference: External reference (e.g. PO number).
        notes: Optional notes about the movement.
        created_by: FK to the user who created the record.
        created_at: Timestamp of the movement.
    """

    __tablename__ = "stock_movements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("products.id", ondelete="CASCADE"), nullable=False
    )
    warehouse_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("warehouses.id", ondelete="CASCADE"), nullable=False
    )
    movement_type: Mapped[MovementType] = mapped_column(
        Enum(MovementType), nullable=False
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    reference: Mapped[str | None] = mapped_column(String(255), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_by: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        server_default=func.now(),
        nullable=False,
    )

    # Relationships
    product = relationship("Product", back_populates="stock_movements", lazy="selectin")
    warehouse = relationship("Warehouse", back_populates="stock_movements", lazy="selectin")
    creator = relationship("User", lazy="selectin")
