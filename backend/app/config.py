"""Application settings loaded from environment variables / .env file."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration.

    Attributes:
        database_url: SQLAlchemy connection string. Defaults to a local
            SQLite file; set DATABASE_URL for Postgres in production.
        cors_origins: Comma-separated list of allowed frontend origins.
        scrape_interval_hours: How often the scheduler re-runs all scrapers.
    """

    database_url: str = "sqlite:///./data/research.db"
    cors_origins: str = "http://localhost:3000"
    scrape_interval_hours: int = 24

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
