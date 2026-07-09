import httpx
import os
from dotenv import load_dotenv
from core.exceptions import ProviderUnavailableError

load_dotenv()

class CloudflareClient:
    """HTTP Transport Layer murni dengan helper metode eksplisit."""
    def __init__(self):
        self.token = os.getenv("HERMES_CF_TOKEN")
        self.account_id = os.getenv("HERMES_CF_ACCOUNT_ID")
        self.zone_id = os.getenv("HERMES_CF_ZONE_ID")
        
        if not self.token or not self.account_id:
            raise ProviderUnavailableError("Kredensial Cloudflare tidak lengkap di .env")

        self.base_url = "https://api.cloudflare.com/client/v4"
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }
        self.client = httpx.Client(base_url=self.base_url, headers=self.headers, timeout=15.0)

    def _get(self, path: str, params: dict = None) -> dict:
        """Helper eksplisit untuk request GET."""
        try:
            response = self.client.get(path, params=params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            raise ProviderUnavailableError(f"Cloudflare API Error ({e.response.status_code}): {str(e)}")
        except httpx.RequestError as e:
            raise ProviderUnavailableError(f"Gagal menjangkau Cloudflare Edge: {str(e)}")
