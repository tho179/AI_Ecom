from pydantic import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "payment-service"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@db:5432/paymentdb"
    RABBITMQ_URL: str = "amqp://guest:guest@rabbitmq:5672/"

    class Config:
        env_file = ".env"


settings = Settings()
