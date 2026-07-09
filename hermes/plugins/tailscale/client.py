from core.settings import settings
from core.http import HTTPTransport
from core.logger import logger
from core.exceptions import ProviderUnavailableError

class TailscaleClient:
    """HTTP Transport Layer Tailscale mengonsumsi engine terpusat HTTPTransport."""
    def __init__(self):
        logger.info("Mengikat Tailscale ke shared HTTPTransport...")
        self.api_key = settings.ts_api_key
        self.tailnet = settings.ts_tailnet

        if not self.api_key or not self.tailnet:
            raise ProviderUnavailableError("Kredensial Tailscale tidak lengkap di settings")

        # Masukkan parameter auth dasar ke pool engine terpusat
        self.transport = HTTPTransport(
            base_url="https://api.tailscale.com/api/v2",
            auth=(self.api_key, "")
        )

    def _get(self, path: str, params: dict = None) -> dict:
        response = self.transport.get(path, params=params)
        
        if response.status_code == 401:
            raise ProviderUnavailableError("Tailscale Auth Failed: API Key tidak valid.")
        if response.status_code == 403:
            raise ProviderUnavailableError("Tailscale Access Denied: Periksa nama Tailnet Anda.")
            
        response.raise_for_status()
        return response.json()

    def close(self) -> None:
        self.transport.close()
