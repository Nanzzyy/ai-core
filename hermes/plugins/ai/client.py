from core.settings import settings
from core.http import HTTPTransport
from core.logger import logger

class AICoreClient:
    """HTTP Transport Layer terisolasi mengonsumsi engine terpusat HTTPTransport."""
    def __init__(self):
        logger.info("Mengikat AI-Core ke shared HTTPTransport...")
        # Menggunakan engine terpusat yang sudah dibekali timeout dan retry otomatis
        self.transport = HTTPTransport(base_url=settings.docker_api_url)

    def _get_text(self, path: str) -> str:
        """Menarik respons teks murni memanfaatkan backbone HTTPTransport."""
        response = self.transport.get(path, headers={"Accept": "application/json, text/plain, */*"})
        response.raise_for_status()
        return response.text.strip()

    def close(self) -> None:
        self.transport.close()
