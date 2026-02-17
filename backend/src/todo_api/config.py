"""Application configuration from environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application settings loaded from environment variables.

    Attributes:
        database_url: PostgreSQL connection string.
        cors_origins: Comma-separated list of allowed CORS origins.
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR).
    """

    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./test.db")
    cors_origins: list[str] = [
        origin.strip()
        for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
    ]
    log_level: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()
