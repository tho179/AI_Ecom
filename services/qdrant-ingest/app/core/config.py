from pydantic import BaseSettings


class Settings(BaseSettings):
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str | None = None
    EMBEDDING_API_URL: str | None = None
    EMBEDDING_API_KEY: str | None = None
    EMBEDDING_MODEL: str = "BAAI/bge-large-en-v1.5"
    COLLECTION: str = "product_chunks"
    VECTOR_SIZE: int = 1024

    class Config:
        env_file = ".env"


settings = Settings()
