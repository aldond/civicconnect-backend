"""Application settings loaded from environment variables (see .env.example)."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    database_url: str = "postgresql+psycopg://civicconnect:change_me@localhost:5432/civicconnect"

    # JWT (set a long random value in .env; never commit it)
    jwt_secret_key: str = "change-me-in-env"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7

    # External services: leave empty to use development mocks
    google_maps_api_key: str = ""
    firebase_credentials_path: str = ""
    cloudinary_url: str = ""


settings = Settings()
