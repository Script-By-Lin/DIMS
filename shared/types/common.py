"""Shared type definitions used across the application."""

from enum import Enum
from typing import TypeVar, Generic, Optional
from pydantic import BaseModel


class MovementType(str, Enum):
    """Stock movement direction."""
    IN = "IN"
    OUT = "OUT"


class UserRole(str, Enum):
    """User roles for authorization."""
    ADMIN = "admin"
    MANAGER = "manager"
    STAFF = "staff"
    VIEWER = "viewer"


T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    """Standard API response wrapper."""
    success: bool = True
    data: Optional[T] = None
    error: Optional[str] = None


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated API response."""
    success: bool = True
    data: Optional[list] = None
    total: int = 0
    page: int = 1
    page_size: int = 20
    error: Optional[str] = None
