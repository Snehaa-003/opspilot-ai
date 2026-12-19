"""Application configuration loaded from environment variables."""

from functools import lru_cache
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field

BACKEND_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=BACKEND_DIR / ".env")


def _parse_bool(value: str | None, default: bool = False) -> bool:
    """Parse a boolean environment variable safely."""
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _parse_origins(value: str | None, default: list[str]) -> list[str]:
    """Parse CORS origins from a comma-separated string or JSON list."""
    if value is None or not value.strip():
        return default

    stripped = value.strip()
    if stripped.startswith("["):
        parsed = json.loads(stripped)
        if isinstance(parsed, list):
            return [str(origin).strip() for origin in parsed if str(origin).strip()]

    return [origin.strip() for origin in stripped.split(",") if origin.strip()]


DEFAULT_CORS_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]


class Settings(BaseModel):
    """Runtime settings for the OpsPilot AI backend."""

    app_name: str = Field(default="OpsPilot AI")
    api_version: str = Field(default="0.1.0")
    api_v1_prefix: str = Field(default="/api/v1")
    environment: str = Field(default="development")
    debug: bool = Field(default=False)
    cors_origins: list[str] = Field(default_factory=lambda: list(DEFAULT_CORS_ORIGINS))


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings loaded from environment variables."""
    return Settings(
        app_name=os.getenv("APP_NAME", "OpsPilot AI"),
        api_version=os.getenv("API_VERSION", "0.1.0"),
        api_v1_prefix=os.getenv("API_V1_PREFIX", "/api/v1"),
        environment=os.getenv("ENVIRONMENT", "development"),
        debug=_parse_bool(os.getenv("DEBUG"), default=False),
        cors_origins=_parse_origins(os.getenv("CORS_ORIGINS"), DEFAULT_CORS_ORIGINS),
    )
