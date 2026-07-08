from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "AI Core Platform"
    VERSION: str = "0.1.0"
    API_PREFIX: str = "/api/v1"
    DEBUG: bool = True
    
    # Telegram Configuration
    TELEGRAM_BOT_TOKEN: Optional[str] = None
    
    # Docker Integration Configuration
    DOCKER_HOST: str = "unix:///var/run/docker.sock"

    class Config:
        env_file = ".env"
        extra = "ignore"

@lru_cache
def get_settings():
    return Settings()
