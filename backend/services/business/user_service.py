"""User business service."""

from typing import Any, Dict, List, Optional, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.logger import logger
from backend.core.security import hash_password
from backend.models.user import User
from backend.repositories.user_repository import UserRepository
from backend.schemas.user import UserCreate, UserUpdate, UserResponse


class UserService:
    """Handles user CRUD and role management."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.user_repo = UserRepository(db)

    async def create_user(self, data: UserCreate) -> UserResponse:
        """Create a new user.

        Args:
            data: User creation data.

        Returns:
            UserResponse with the created user.

        Raises:
            HTTPException: If email already exists.
        """
        existing = await self.user_repo.get_by_email(data.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

        user_data = {
            "email": data.email,
            "password_hash": hash_password(data.password),
            "full_name": data.full_name,
            "role": data.role,
        }
        user = await self.user_repo.create(user_data)
        logger.info("User created: %s", user.email)
        return UserResponse.model_validate(user)

    async def get_user(self, user_id: int) -> UserResponse:
        """Get a user by ID.

        Args:
            user_id: The user's primary key.

        Returns:
            UserResponse.

        Raises:
            HTTPException: If user not found.
        """
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        return UserResponse.model_validate(user)

    async def get_users(
        self, page: int = 1, page_size: int = 20, sort_by: str = "id", sort_order: str = "desc"
    ) -> Tuple[List[UserResponse], int]:
        """Get paginated list of users.

        Args:
            page: Page number.
            page_size: Items per page.
            sort_by: Sort field.
            sort_order: Sort direction.

        Returns:
            Tuple of (list of UserResponse, total count).
        """
        users, total = await self.user_repo.get_all(page, page_size, sort_by, sort_order)
        return [UserResponse.model_validate(u) for u in users], total

    async def update_user(self, user_id: int, data: UserUpdate) -> UserResponse:
        """Update an existing user.

        Args:
            user_id: The user's primary key.
            data: Fields to update.

        Returns:
            Updated UserResponse.

        Raises:
            HTTPException: If user not found.
        """
        update_data = data.model_dump(exclude_unset=True)
        user = await self.user_repo.update(user_id, update_data)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        logger.info("User updated: id=%d", user_id)
        return UserResponse.model_validate(user)

    async def delete_user(self, user_id: int) -> bool:
        """Delete a user.

        Args:
            user_id: The user's primary key.

        Returns:
            True if deleted.

        Raises:
            HTTPException: If user not found.
        """
        deleted = await self.user_repo.delete(user_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        logger.info("User deleted: id=%d", user_id)
        return True

    async def update_role(self, user_id: int, role: str) -> UserResponse:
        """Update a user's role.

        Args:
            user_id: The user's primary key.
            role: New role value.

        Returns:
            Updated UserResponse.

        Raises:
            HTTPException: If user not found or role invalid.
        """
        valid_roles = {"admin", "manager", "staff", "viewer"}
        if role not in valid_roles:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid role. Must be one of: {', '.join(valid_roles)}",
            )
        user = await self.user_repo.update(user_id, {"role": role})
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        logger.info("User role updated: id=%d, role=%s", user_id, role)
        return UserResponse.model_validate(user)
