"""Authentication schemas."""

from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    """Login request body.

    Attributes:
        email: User email address.
        password: User password.
    """
    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password")


class RegisterRequest(BaseModel):
    """Registration request body.

    Attributes:
        email: User email address.
        password: User password (min 6 chars).
        full_name: User full name.
    """
    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password")
    full_name: str = Field(..., min_length=1, description="User full name")


class TokenResponse(BaseModel):
    """JWT token response.

    Attributes:
        access_token: The JWT access token.
        token_type: Token type (always 'bearer').
    """
    access_token: str
    token_type: str = "bearer"
