from pydantic import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "shipping-service"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@db:5432/shippingdb"

    class Config:
        env_file = ".env"


settings = Settings()
