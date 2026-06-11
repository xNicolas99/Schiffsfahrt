import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "YachtPlus V2"
    API_V1_STR: str = "/api/v1"

    # Data Persistence (Step 1.4)
    CONFIG_DIR: str = os.getenv("CONFIG_DIR", "/app/config")

    # SQLite is default, but postgres is possible via DATABASE_URL
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{os.path.join(CONFIG_DIR, 'database.db')}")

    model_config = SettingsConfigDict(case_sensitive=True)

settings = Settings()
