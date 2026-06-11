"""Core application configuration and settings."""
from typing import Any

from pydantic import Field, PostgresDsn, computed_field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    app_name: str = "ecom-ops-brain"
    version: str = "0.1.0"
    debug: bool = False
    environment: str = "development"

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    # Database
    database_url: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/ecom_ops_brain",
        alias="DATABASE_URL",
    )
    alembic_database_url: str = Field(
        default="postgresql://postgres:postgres@localhost:5432/ecom_ops_brain",
        alias="ALEMBIC_DATABASE_URL",
    )

    # JWT & Security
    secret_key: str = Field(default="dev-key-change-in-production", alias="SECRET_KEY")
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    # LLM & Services
    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_model: str = "gpt-4o"
    embedding_model: str = "text-embedding-3-small"

    # Qdrant Vector Database
    qdrant_host: str = "localhost"
    qdrant_port: int = 6333
    qdrant_api_key: str = Field(default="", alias="QDRANT_API_KEY")

    # Temporal Workflow Engine
    temporal_host: str = "localhost"
    temporal_port: int = 7233
    temporal_namespace: str = "default"

    # Observability
    langfuse_public_key: str = Field(default="", alias="LANGFUSE_PUBLIC_KEY")
    langfuse_secret_key: str = Field(default="", alias="LANGFUSE_SECRET_KEY")
    langfuse_enabled: bool = True
    langsmith_api_key: str = Field(default="", alias="LANGSMITH_API_KEY")
    langsmith_project: str = "ecom-ops-brain"
    langsmith_tracing: bool = False
    langchain_tracing_v2: bool = False

    # Logging
    log_level: str = "INFO"
    log_format: str = "json"

    # Rate Limiting
    rate_limit_enabled: bool = True
    rate_limit_requests_per_minute: int = 60

    # CORS
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:8000"]

    # Optional Integrations
    slack_webhook_url: str = Field(default="", alias="SLACK_WEBHOOK_URL")
    sentry_dsn: str = Field(default="", alias="SENTRY_DSN")

    class Config:
        env_file = ".env"
        case_sensitive = False

    @computed_field
    @property
    def qdrant_url(self) -> str:
        """Computed Qdrant URL from host and port."""
        return f"http://{self.qdrant_host}:{self.qdrant_port}"

    @computed_field
    @property
    def temporal_address(self) -> str:
        """Computed Temporal address from host and port."""
        return f"{self.temporal_host}:{self.temporal_port}"


# Global settings instance
settings = Settings()
