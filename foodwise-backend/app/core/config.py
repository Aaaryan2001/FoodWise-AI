"""
Application settings.

All values are read from the ".env" file in the project root (foodwise-backend/.env),
so no passwords are ever written in the Python code.
"""
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# foodwise-backend/  (two folders above this file: app/core/config.py)
BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    # General
    app_name: str = "FoodWise API"
    app_version: str = "0.1.0"
    debug: bool = False

    # MySQL connection (matches the existing database "foodwise_db")
    db_host: str = "localhost"
    db_port: int = 3306
    db_name: str = "foodwise_db"
    db_user: str          # required: must be set in .env
    db_password: str      # required: must be set in .env

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
