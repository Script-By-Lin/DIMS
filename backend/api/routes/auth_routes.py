"""Authentication routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.controllers.auth_controller import AuthController
from backend.core.database import get_db
from backend.core.security import get_current_user
from backend.models.user import User
from backend.schemas.auth import LoginRequest, RegisterRequest
from backend.schemas.common import APIResponse

router = APIRouter()


@router.post("/register", response_model=APIResponse)
async def register(
    request: RegisterRequest,
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Register a new user account."""
    return await AuthController.register(request, db)


@router.post("/login", response_model=APIResponse)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Authenticate and receive a JWT token."""
    return await AuthController.login(request, db)


@router.post("/refresh", response_model=APIResponse)
async def refresh_token(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> APIResponse:
    """Refresh JWT token for the current user."""
    return await AuthController.refresh(current_user.id, db)
