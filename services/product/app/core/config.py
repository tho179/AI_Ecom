"""
Application configuration module.

Loads settings from environment variables and .env file
using pydantic-settings with the PRODUCT_ prefix.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Product Service application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="PRODUCT_",
        case_sensitive=False,
    )

    # ── Application ──────────────────────────────────────────────
    APP_NAME: str = "Product Service"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # ── Database ─────────────────────────────────────────────────
    DATABASE_URL: str = (
        "postgresql+asyncpg://ai_ecommerce:ai_ecommerce@localhost:5432/ai_ecommerce"
    )
    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 10
    DB_ECHO: bool = False

    # ── RabbitMQ ─────────────────────────────────────────────────
    RABBITMQ_URL: str = "amqp://guest:guest@localhost:5672/"

    # ── CORS ─────────────────────────────────────────────────────
    CORS_ORIGINS: list[str] = ["*"]

    # ── Logging ──────────────────────────────────────────────────
    LOG_LEVEL: str = "INFO"


settings = Settings()
