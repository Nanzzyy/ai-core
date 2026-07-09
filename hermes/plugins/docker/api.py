import httpx
from core.settings import settings
from core.exceptions import ProviderUnavailableError, ResourceNotFoundError

class DockerBackendClient:
    """Client untuk berinteraksi dengan Docker Engine API Endpoint."""
    def __init__(self):
        # Migrasi ke Pydantic Settings & Terpusat Timeout (H7.5D)
        self.client = httpx.Client(
            base_url=settings.docker_api_url.rstrip('/'), 
            timeout=httpx.Timeout(settings.http_timeout)
        )

    def list_containers(self) -> list:
        try:
            # Jika nanti URL dipindahkan ke port AI-Core asli, endpoint ini akan langsung aktif kembali
            response = self.client.get("/containers")
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise ResourceNotFoundError("Endpoint /containers tidak ditemukan di backend node.")
            raise ProviderUnavailableError(f"API Error: {str(e)}")
        except httpx.RequestError as e:
            raise ProviderUnavailableError(f"Gagal menjangkau AI-Core Backend Node: {str(e)}")
