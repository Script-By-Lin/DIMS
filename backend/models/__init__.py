"""Models package — import all models so they register with SQLAlchemy Base."""

from backend.models.base import BaseModel
from backend.models.user import User, UserRole
from backend.models.category import Category
from backend.models.supplier import Supplier
from backend.models.product import Product
from backend.models.warehouse import Warehouse
from backend.models.stock_movement import StockMovement, MovementType

__all__ = [
    "BaseModel",
    "User",
    "UserRole",
    "Category",
    "Supplier",
    "Product",
    "Warehouse",
    "StockMovement",
    "MovementType",
]
