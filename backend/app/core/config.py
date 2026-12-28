from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_ENV_FILE = Path(__file__).resolve().parents[3] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ROOT_ENV_FILE) if ROOT_ENV_FILE.exists() else None,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(default="ReviewLens AI", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    app_version: str = "0.1.0"
    phase: str = "RL-BASE"
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    backend_host: str = Field(default="127.0.0.1", alias="BACKEND_HOST")
    backend_port: int = Field(default=8000, alias="BACKEND_PORT")
    backend_cors_origins: str = Field(
        default="http://127.0.0.1:5173,http://localhost:5173",
        alias="BACKEND_CORS_ORIGINS",
    )

    database_url: str = Field(
        default="postgresql+psycopg://reviewlens_dev:reviewlens_dev_password_change_me@127.0.0.1:5433/reviewlens",
        alias="DATABASE_URL",
    )
    ai_service_url: str = Field(default="http://127.0.0.1:8100", alias="AI_SERVICE_URL")
    ai_service_timeout_seconds: float = Field(default=5.0, alias="AI_SERVICE_TIMEOUT_SECONDS")

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.backend_cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
