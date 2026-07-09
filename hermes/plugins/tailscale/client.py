import httpx
from core.settings import settings
from core.exceptions import ProviderUnavailableError

class TailscaleClient:
    """Lapisan Transport Jaringan resmi untuk API Tailscale sesuai ADR-0005 (RC1-Fix)."""
    def __init__(self):
        self.api_key = settings.ts_api_key
        self.tailnet = settings.ts_tailnet
        
        if not self.api_key:
            from core.logger import logger
            logger.warning("Tailscale API Key kosong di settings. Berjalan dalam mode degradasi.")

        self.base_url = f"https://api.tailscale.com/api/v2/tailnet/{self.tailnet}"
        self.client = httpx.Client(
            auth=(self.api_key, ""),
            timeout=httpx.Timeout(settings.http_timeout)
        )

    def _get(self, path: str) -> dict:
        """Metode jembatan untuk mengeksekusi request GET secara aman."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = self.client.get(url)
        response.raise_for_status()
        return response.json()
