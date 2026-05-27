"""Supplier SQLAlchemy model."""

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import BaseModel


class Supplier(BaseModel):
    """Supplier model.

    Attributes:
        name: Supplier company name.
        contact_email: Contact email address.
        phone: Contact phone number.
        address: Physical address.
        products: Relationship to supplied products.
    """

    __tablename__ = "suppliers"

    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    contact_email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    address: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    products = relationship("Product", back_populates="supplier", lazy="selectin")
