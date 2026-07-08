import docker
from typing import List
from app.core.settings import get_settings
from app.core.logger import app_logger

settings = get_settings()

class DockerIntegrationClient:
    def __init__(self):
        self.base_url = settings.DOCKER_HOST
        self._client = None

    @property
    def client(self) -> docker.DockerClient:
        """Lazy initialization untuk Docker SDK Client menggunakan parameter dari settings."""
        if self._client is None:
            try:
                self._client = docker.DockerClient(base_url=self.base_url)
            except Exception as e:
                app_logger.error(f"Critical failure initializing Docker SDK via {self.base_url}: {str(e)}")
                raise e
        return self._client

    def ping_daemon(self) -> bool:
        """Memeriksa responsivitas Docker daemon tanpa menelan pengecualian fatal."""
        try:
            return self.client.ping()
        except Exception as e:
            app_logger.error(f"Docker daemon execution ping failed at host {self.base_url}: {str(e)}")
            raise e

    def get_containers(self, all_containers: bool = True) -> List[docker.models.containers.Container]:
        """Mengembalikan objek koleksi container murni milik Docker SDK."""
        try:
            return self.client.containers.list(all=all_containers)
        except Exception as e:
            app_logger.error(f"Failed to extract container list from SDK layer: {str(e)}")
            raise e

    def get_container(self, container_id: str) -> docker.models.containers.Container:
        """Mengambil objek tunggal container murni dari SDK layer."""
        try:
            return self.client.containers.get(container_id)
        except Exception as e:
            app_logger.error(f"SDK failed to fetch container container reference for '{container_id}': {str(e)}")
            raise e
