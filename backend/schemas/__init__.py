"""Pydantic schemas package."""

from backend.schemas.common import APIResponse, PaginatedResponse, QueryParams
from backend.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from backend.schemas.user import UserCreate, UserUpdate, UserResponse
from backend.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from backend.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from backend.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierResponse
from backend.schemas.warehouse import WarehouseCreate, WarehouseUpdate, WarehouseResponse
from backend.schemas.stock_movement import StockMovementCreate, StockMovementResponse

__all__ = [
    "APIResponse",
    "PaginatedResponse",
    "QueryParams",
    "LoginRequest",
    "RegisterRequest",
    "TokenResponse",
    "UserCreate",
    "UserUpdate",
    "UserResponse",
    "ProductCreate",
    "ProductUpdate",
    "ProductResponse",
    "CategoryCreate",
    "CategoryUpdate",
    "CategoryResponse",
    "SupplierCreate",
    "SupplierUpdate",
    "SupplierResponse",
    "WarehouseCreate",
    "WarehouseUpdate",
    "WarehouseResponse",
    "StockMovementCreate",
    "StockMovementResponse",
]
