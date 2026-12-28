from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_ENV_FILE = Path(__file__).resolve().parents[3] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ROOT_ENV_FILE) if ROOT_ENV_FILE.exists() else None,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(default="ReviewLens AI Service", alias="AI_SERVICE_NAME")
    app_version: str = "0.1.0"
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    ai_service_host: str = Field(default="127.0.0.1", alias="AI_SERVICE_HOST")
    ai_service_port: int = Field(default=8100, alias="AI_SERVICE_PORT")
    ai_device: Literal["auto", "cpu", "cuda"] = Field(default="auto", alias="AI_DEVICE")

    sentiment_model_path: str | None = Field(default=None, alias="SENTIMENT_MODEL_PATH")
    topic_model_path: str | None = Field(default=None, alias="TOPIC_MODEL_PATH")


@lru_cache
def get_settings() -> Settings:
    return Settings()
