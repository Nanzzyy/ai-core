from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="/opt/ai-core/hermes/.env",
        env_prefix="HERMES_",
        extra="ignore"
    )

    # Core System Settings
    debug: bool = False
    
    # H7.5D — Timeout Policy Terpusat (Default: 10 detik)
    http_timeout: float = 10.0

    # Docker / AI-Core Transport Settings
    docker_api_url: str = "http://localhost:8000"

    # Cloudflare Credentials
    cf_api_key: str | None = None
    cf_email: str | None = None

    # Tailscale Credentials
    ts_api_key: str | None = None
    ts_tailnet: str | None = None

settings = Settings()
