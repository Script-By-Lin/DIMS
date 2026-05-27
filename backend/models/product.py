"""Product SQLAlchemy model."""

from decimal import Decimal

from sqlalchemy import ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import BaseModel


class Product(BaseModel):
    """Product model.

    Attributes:
        sku: Unique stock-keeping unit identifier.
        name: Product name.
        description: Optional product description.
        category_id: FK to categories table.
        supplier_id: FK to suppliers table.
        unit_price: Price per unit (Decimal).
        quantity: Current stock quantity.
        reorder_level: Threshold to trigger reorder alerts.
    """

    __tablename__ = "products"

    sku: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    category_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("categories.id", ondelete="SET NULL"), nullable=True
    )
    supplier_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("suppliers.id", ondelete="SET NULL"), nullable=True
    )
    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(precision=12, scale=2), nullable=False, default=Decimal("0.00")
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    reorder_level: Mapped[int] = mapped_column(Integer, nullable=False, default=10)

    # Relationships
    category = relationship("Category", back_populates="products", lazy="selectin")
    supplier = relationship("Supplier", back_populates="products", lazy="selectin")
    stock_movements = relationship("StockMovement", back_populates="product", lazy="selectin")
