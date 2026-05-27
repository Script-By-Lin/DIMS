"""Auth controller — thin wrapper calling AuthService."""

from sqlalchemy.ext.asyncio import AsyncSession

from backend.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from backend.schemas.common import APIResponse
from backend.services.business.auth_service import AuthService


class AuthController:
    """Delegates authentication operations to AuthService."""

    @staticmethod
    async def register(request: RegisterRequest, db: AsyncSession) -> APIResponse:
        """Register a new user.

        Args:
            request: Registration payload.
            db: Database session.

        Returns:
            Standard APIResponse with user data.
        """
        service = AuthService(db)
        user = await service.register(request)
        return APIResponse.ok(user)

    @staticmethod
    async def login(request: LoginRequest, db: AsyncSession) -> APIResponse:
        """Login and return JWT.

        Args:
            request: Login credentials.
            db: Database session.

        Returns:
            Standard APIResponse with token data.
        """
        service = AuthService(db)
        token = await service.login(request)
        return APIResponse.ok(token.model_dump())

    @staticmethod
    async def refresh(user_id: int, db: AsyncSession) -> APIResponse:
        """Refresh JWT for current user.

        Args:
            user_id: Authenticated user ID.
            db: Database session.

        Returns:
            Standard APIResponse with new token.
        """
        service = AuthService(db)
        token = await service.refresh_token(user_id)
        return APIResponse.ok(token.model_dump())
