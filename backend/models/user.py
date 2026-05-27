"""User SQLAlchemy model."""

import enum

from sqlalchemy import Boolean, Enum, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.base import BaseModel


class UserRole(str, enum.Enum):
    """Enumeration of user roles."""
    ADMIN = "admin"
    MANAGER = "manager"
    STAFF = "staff"
    VIEWER = "viewer"


class User(BaseModel):
    """User account model.

    Attributes:
        email: Unique email address.
        password_hash: Bcrypt-hashed password.
        full_name: Display name.
        role: One of admin, manager, staff, viewer.
        is_active: Whether the account is active.
    """

    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole), default=UserRole.STAFF, nullable=False
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
