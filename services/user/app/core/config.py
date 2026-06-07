from pydantic import BaseSettings
from typing import Any


class Settings(BaseSettings):
    PROJECT_NAME: str = "user-service"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@db:5432/userdb"
    REDIS_URL: str = "redis://redis:6379/0"
    JWT_SECRET: str = "CHANGEME_CHANGE_ME"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30
    ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"


settings = Settings()
