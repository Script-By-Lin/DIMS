"""Common schemas: standard API response, pagination, and query params."""

from typing import Any, Generic, List, Optional, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class APIResponse(BaseModel):
    """Standard API response wrapper.

    Attributes:
        success: Whether the request succeeded.
        data: Response payload.
        error: Error message if request failed.
    """
    success: bool = True
    data: Optional[Any] = None
    error: Optional[str] = None

    @classmethod
    def ok(cls, data: Any = None) -> "APIResponse":
        """Create a successful response."""
        return cls(success=True, data=data, error=None)

    @classmethod
    def fail(cls, error: str) -> "APIResponse":
        """Create a failed response."""
        return cls(success=False, data=None, error=error)


class PaginatedResponse(BaseModel):
    """Paginated list response.

    Attributes:
        items: List of result items.
        total: Total count of matching records.
        page: Current page number (1-indexed).
        page_size: Number of items per page.
        pages: Total number of pages.
    """
    items: List[Any] = []
    total: int = 0
    page: int = 1
    page_size: int = 20
    pages: int = 0


class QueryParams(BaseModel):
    """Common query parameters for list endpoints.

    Attributes:
        page: Page number (1-indexed).
        page_size: Items per page.
        search: Optional search term.
        sort_by: Field to sort by.
        sort_order: asc or desc.
    """
    page: int = Field(default=1, ge=1, description="Page number (1-indexed)")
    page_size: int = Field(default=20, ge=1, le=100, description="Items per page")
    search: Optional[str] = Field(default=None, description="Search term")
    sort_by: Optional[str] = Field(default="id", description="Sort field")
    sort_order: Optional[str] = Field(default="desc", description="Sort order: asc or desc")
