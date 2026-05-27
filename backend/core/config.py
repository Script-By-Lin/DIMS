"""Application configuration loaded from environment variables."""

from typing import List

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from .env file and environment variables."""

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://user:password@host:5432/inventory_db"

    # JWT
    JWT_SECRET: str = "change-this-secret"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 30

    # MCP Configuration
    MCP_SERVER_URL: str = "http://localhost:5000"
    MCP_API_KEY: str = ""
    MCP_TIMEOUT: int = 30

    # External APIs
    EXTERNAL_API_KEY: str = ""
    EMAIL_API_KEY: str = ""
    STORAGE_API_KEY: str = ""

    # App
    APP_NAME: str = "Inventory Management System"
    APP_ENV: str = "development"
    APP_DEBUG: bool = True
    CORS_ORIGINS: str = "http://localhost:3000"

    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS_ORIGINS string into a list."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


settings = Settings()
