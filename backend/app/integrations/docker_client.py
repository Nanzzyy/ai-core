import docker
import requests
from app.core.settings import get_settings
from app.exceptions.docker import ContainerNotFoundError, DockerEngineUnavailableError, DockerDomainError

class DockerIntegrationClient:
    def __init__(self, base_url: str = None):
        settings = get_settings()
        url = base_url or settings.DOCKER_HOST
        self.client = docker.DockerClient(base_url=url)

    def get_containers(self) -> list:
        try:
            return self.client.containers.list(all=True)
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")

    def get_container(self, container_id: str):
        try:
            return self.client.containers.get(container_id)
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")

    def start_container(self, container_id: str):
        """Mengaktifkan kontainer dengan memanfaatkan get_container internal."""
        try:
            container = self.get_container(container_id)
            container.start()
            return container
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        except docker.errors.APIError as e:
            raise DockerDomainError(f"Docker API Error: {str(e)}")

    def stop_container(self, container_id: str):
        """Menghentikan kontainer dengan memanfaatkan get_container internal."""
        try:
            container = self.get_container(container_id)
            container.stop()
            return container
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        except docker.errors.APIError as e:
            raise DockerDomainError(f"Docker API Error: {str(e)}")

    def restart_container(self, container_id: str):
        """Memaksa restart kontainer melalui Docker SDK."""
        try:
            container = self.get_container(container_id)
            container.restart()
            return container
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        except docker.errors.APIError as e:
            raise DockerDomainError(f"Docker API Error: {str(e)}")

    def pause_container(self, container_id: str):
        """Menunda alokasi CPU kontainer (pause) melalui Docker SDK."""
        try:
            container = self.get_container(container_id)
            container.pause()
            return container
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        except docker.errors.APIError as e:
            raise DockerDomainError(f"Docker API Error: {str(e)}")

    def unpause_container(self, container_id: str):
        """Melanjutkan alokasi CPU kontainer (unpause) melalui Docker SDK."""
        try:
            container = self.get_container(container_id)
            container.unpause()
            return container
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        except docker.errors.APIError as e:
            raise DockerDomainError(f"Docker API Error: {str(e)}")
  
    def kill_container(self, container_id: str):
        """Menghentikan kontainer secara paksa (SIGKILL) melalui Docker SDK."""
        try:
            container = self.get_container(container_id)
            container.kill()
            return container
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        except docker.errors.APIError as e:
            raise DockerDomainError(f"Docker API Error: {str(e)}")

    def get_container_logs(self, container_id: str, tail: int, stdout: bool, stderr: bool, timestamps: bool) -> bytes:
        """Menarik snapshot log mentah berupa bytes melalui delegasi get_container internal."""
        try:
            container = self.get_container(container_id)
            raw_logs = container.logs(
                tail=tail,
                stdout=stdout,
                stderr=stderr,
                timestamps=timestamps,
                stream=False
            )
            return raw_logs
        except docker.errors.NotFound:
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        except requests.exceptions.ConnectionError:
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        except docker.errors.APIError as e:
            raise DockerDomainError(f"Docker API Error: {str(e)}")
