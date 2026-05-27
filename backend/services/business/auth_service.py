"""Authentication business service."""

from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.logger import logger
from backend.core.security import create_access_token, hash_password, verify_password
from backend.repositories.user_repository import UserRepository
from backend.schemas.auth import LoginRequest, RegisterRequest, TokenResponse


class AuthService:
    """Handles registration, login, and token refresh logic."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.user_repo = UserRepository(db)

    async def register(self, request: RegisterRequest) -> dict:
        """Register a new user account.

        Args:
            request: Registration data.

        Returns:
            Dict with new user info.

        Raises:
            HTTPException: If email is already taken.
        """
        existing = await self.user_repo.get_by_email(request.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

        user_data = {
            "email": request.email,
            "password_hash": hash_password(request.password),
            "full_name": request.full_name,
            "role": "staff",
        }
        user = await self.user_repo.create(user_data)
        logger.info("New user registered: %s", user.email)
        return {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role.value if hasattr(user.role, "value") else user.role,
        }

    async def login(self, request: LoginRequest) -> TokenResponse:
        """Authenticate user and return JWT token.

        Args:
            request: Login credentials.

        Returns:
            TokenResponse with access token.

        Raises:
            HTTPException: If credentials are invalid.
        """
        user = await self.user_repo.get_by_email(request.email)
        if not user or not verify_password(request.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Account is deactivated",
            )

        token = create_access_token(
            data={
                "sub": str(user.id),
                "email": user.email,
                "role": user.role.value if hasattr(user.role, "value") else user.role,
            }
        )
        logger.info("User logged in: %s", user.email)
        return TokenResponse(access_token=token)

    async def refresh_token(self, user_id: int) -> TokenResponse:
        """Issue a fresh token for an already-authenticated user.

        Args:
            user_id: The authenticated user's ID.

        Returns:
            TokenResponse with new access token.

        Raises:
            HTTPException: If user not found.
        """
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found",
            )
        token = create_access_token(
            data={
                "sub": str(user.id),
                "email": user.email,
                "role": user.role.value if hasattr(user.role, "value") else user.role,
            }
        )
        return TokenResponse(access_token=token)
