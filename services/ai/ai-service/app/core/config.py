from pydantic import BaseSettings


class Settings(BaseSettings):
    OPENAI_API_URL: str = "https://api.openai.com"
    OPENAI_API_KEY: str
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str | None = None
    QDRANT_COLLECTION: str = "ai_documents"
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str
    REDIS_URL: str = "redis://localhost:6379/2"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    COMPLETION_MODEL: str = "gpt-4o-mini"

    class Config:
        env_file = ".env"


settings = Settings()
