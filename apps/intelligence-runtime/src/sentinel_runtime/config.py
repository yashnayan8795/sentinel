from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SENTINEL_RUNTIME_", extra="ignore")

    bind_address: str = "127.0.0.1"
    port: int = Field(default=8081, ge=1024, le=65535)
    max_summary_characters: int = Field(default=200, ge=1, le=200)
    request_timeout_seconds: float = Field(default=3.0, gt=0, le=30)
    provider_base_url: HttpUrl | None = None
    authorized_providers: frozenset[str] = frozenset()
    authorized_tools: frozenset[str] = frozenset()
    authorized_scopes: frozenset[str] = frozenset()
    max_context_tokens: int = Field(default=2048, ge=1, le=8192)
    max_concurrency: int = Field(default=1, ge=1, le=8)
    max_deadline_ms: int = Field(default=3000, ge=100, le=30000)


settings = Settings()
