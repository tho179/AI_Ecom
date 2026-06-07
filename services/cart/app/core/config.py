from pydantic import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "cart-service"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@db:5432/cartdb"
    REDIS_URL: str = "redis://redis:6379/1"

    class Config:
        env_file = ".env"


settings = Settings()
