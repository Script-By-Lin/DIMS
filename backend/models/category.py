"""Category SQLAlchemy model."""

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import BaseModel


class Category(BaseModel):
    """Product category model.

    Attributes:
        name: Category name (unique).
        description: Optional category description.
        products: Relationship to associated products.
    """

    __tablename__ = "categories"

    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    products = relationship("Product", back_populates="category", lazy="selectin")
