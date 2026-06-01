from functools import lru_cache
from typing import Annotated

from pydantic import AnyHttpUrl, Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    environment: str = "local"
    log_level: str = "INFO"
    service_name: str = "asm-service"

    database_url: str = Field(..., validation_alias="DATABASE_URL")
    redis_url: str = "redis://redis:6379/0"
    neo4j_uri: str = "bolt://neo4j:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "change-me-neo4j"

    jwt_issuer: str = "asm-intelligence"
    jwt_audience: str = "asm-platform"
    jwt_secret: str = Field(..., validation_alias="JWT_SECRET")
    oidc_discovery_url: str | None = None
    oidc_client_id: str | None = None

    api_cors_origins: Annotated[list[str], NoDecode] = ["http://localhost", "http://localhost:3000"]
    audit_log_to_stdout: bool = True
    assessment_allowlist: str = "localhost,127.0.0.1,host.docker.internal"
    assessment_rate_limit_seconds: int = 30

    @field_validator("api_cors_origins", mode="before")
    @classmethod
    def split_origins(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value

    @field_validator("oidc_discovery_url")
    @classmethod
    def validate_oidc_url(cls, value: str | None) -> str | None:
        if value in ("", None):
            return None
        AnyHttpUrl(value)
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
