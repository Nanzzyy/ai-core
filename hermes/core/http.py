import httpx
from core.settings import settings
from core.logger import logger
from core.policy import with_retry
from core.exceptions import ProviderUnavailableError

class HTTPTransport:
    """Centralized HTTP Engine dengan pooling, logging, retry, dan timeout terpadu."""
    def __init__(self, base_url: str, auth: tuple = None):
        self.base_url = base_url.rstrip('/')
        self.client = httpx.Client(
            auth=auth,
            timeout=httpx.Timeout(settings.http_timeout)
        )
        logger.debug(f"HTTPTransport pool diinisialisasi untuk Base URL: {self.base_url}")

    @with_retry(max_retries=3, initial_delay=1.0)
    def get(self, path: str, params: dict = None, headers: dict = None) -> httpx.Response:
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.debug(f"HTTPTransport GET request -> {url}")
        try:
            response = self.client.get(url, params=params, headers=headers)
            logger.debug(f"HTTPTransport respons diterima: {response.status_code}")
            return response
        except httpx.RequestError as e:
            logger.error(f"HTTPTransport Transport Error pada {path}: {str(e)}")
            raise ProviderUnavailableError(f"Koneksi terputus: {str(e)}")

    def close(self) -> None:
        self.client.close()
