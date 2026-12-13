"""Application configuration loaded from environment variables."""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Central settings for the AutoCare AI backend."""

    APP_TITLE: str = "AutoCare AI API"
    APP_VERSION: str = "1.0.0"
    MONGODB_URL: str = os.getenv("MONGODB_URL", "").strip()
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "autocare_ai").strip() or "autocare_ai"


settings = Settings()
