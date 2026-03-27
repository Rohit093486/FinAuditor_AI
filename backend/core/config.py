"""Application configuration module."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_", extra="ignore")

    app_name: str = "coa-classification-service"
    environment: Literal["local", "dev", "staging", "prod"] = "local"
    log_level: str = "INFO"
    api_prefix: str = "/api/v1"

    postgres_dsn: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/finance"
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "password"

    redis_url: str = "redis://localhost:6379/0"
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_feedback_topic: str = "coa.feedback"

    embedding_model: str = "text-embedding-3-small"
    llm_provider: Literal["openai", "local", "mock"] = "mock"
    llm_model: str = "gpt-4.1-mini"
    openai_api_key: str = Field(default="", repr=False)
    local_llm_url: str = "http://localhost:11434/api/generate"

    vector_top_k: int = 5
    request_timeout_seconds: int = 30


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()
