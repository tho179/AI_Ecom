from pydantic import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "order-service"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@db:5432/orderdb"
    RABBITMQ_URL: str = "amqp://guest:guest@rabbitmq:5672/"

    class Config:
        env_file = ".env"


settings = Settings()
