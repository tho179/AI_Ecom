from pydantic import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "search-service"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@db:5432/searchdb"
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str | None = None
    QDRANT_COLLECTION: str = "documents"

    class Config:
        env_file = ".env"


settings = Settings()
