from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Loads all environment variables required by the API."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="allow")

    DB_USERNAME: str
    DB_PASSWORD: str
    DB_DSN: str
    DB_POOL_MIN: int = 1
    DB_POOL_MAX: int = 5

    PROFISSIONAL_ACCESS_CODE: str
    TELECONSULTA_BASE_URL: str = "https://meet.hc-teleconsulta.com/rooms/"

    ALLOWED_ORIGINS: str = "http://localhost:5173,https://hc-teleconsulta-pg.vercel.app"

    KEEP_ALIVE_PING_URL: str | None = None
    KEEP_ALIVE_INTERVAL: int = 300

    def database_url(self) -> str:
        """Builds an Oracle DSN compatible with SQLAlchemy."""
        return f"oracle+oracledb://{self.DB_USERNAME}:{self.DB_PASSWORD}@{self.DB_DSN}"

    def cors_origins(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
