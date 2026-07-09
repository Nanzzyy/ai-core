import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Manajer konfigurasi terpusat untuk seluruh sirkuit Hermes (v0.1.0-RC1)."""
    
    @property
    def debug(self) -> bool:
        return os.getenv("DEBUG", "false").lower() == "true"

    @property
    def http_timeout(self) -> float:
        return float(os.getenv("HTTP_TIMEOUT", "10.0"))

    @property
    def docker_api_url(self) -> str:
        return os.getenv("DOCKER_API_URL", "http://localhost:8000")

    @property
    def cloudflare_token(self) -> str:
        return os.getenv("CLOUDFLARE_API_TOKEN", "")

    @property
    def tailscale_key(self) -> str:
        return os.getenv("TAILSCALE_API_KEY", "")

    @property
    def ts_api_key(self) -> str:
        # Alias jembatan untuk kompatibilitas plugin Tailscale
        return self.tailscale_key

    @property
    def ts_tailnet(self) -> str:
        # Mengambil nama tailnet dari env, default menggunakan '-' jika kosong
        return os.getenv("TAILSCALE_TAILNET", "-")

    @property
    def telegram_token(self) -> str:
        return os.getenv("TELEGRAM_BOT_TOKEN", "")

    @property
    def telegram_chat_id(self) -> str:
        return os.getenv("TELEGRAM_CHAT_ID", "")

settings = Settings()
