from typing import List, Optional
import docker
from app.integrations.docker_client import DockerIntegrationClient
from app.schemas.docker import ContainerSummary, SystemSummary, ContainerDetail

class DockerService:
    def __init__(self, docker_client: Optional[DockerIntegrationClient] = None):
        self.docker_client = docker_client or DockerIntegrationClient()

    def _resolve_image_name(self, container: docker.models.containers.Container) -> str:
        """Helper private untuk mengekstrak identitas nama image."""
        tags = container.image.tags
        if tags:
            return tags[0]
        return container.image.short_id

    def _resolve_networks(self, attrs: dict) -> list[str]:
        """Helper private untuk mengekstrak seluruh nama network yang terikat pada kontainer."""
        network_settings = attrs.get("NetworkSettings", {})
        networks = network_settings.get("Networks", {})
        return list(networks.keys()) if networks else []

    def _resolve_restart_policy(self, attrs: dict) -> str | None:
        """Helper private untuk mengekstrak nama kebijakan restart secara aman."""
        host_config = attrs.get("HostConfig", {})
        restart_policy = host_config.get("RestartPolicy", {})
        policy_name = restart_policy.get("Name")
        # Jika string kosong atau tidak diatur, kembalikan None agar kontrak API jujur
        return policy_name if policy_name else None

    def get_containers_summary(self) -> List[ContainerSummary]:
        """Mengambil daftar kontainer ringkas."""
        raw_containers = self.docker_client.get_containers(all_containers=True)
        formatted_containers = []
        
        for container in raw_containers:
            formatted_containers.append(
                ContainerSummary(
                    id=container.short_id,
                    name=container.name.strip("/"),
                    image=self._resolve_image_name(container),
                    state=container.status
                )
            )
        return formatted_containers

    def get_system_stats_summary(self) -> SystemSummary:
        """Mengagregasi status sistem Docker Engine global."""
        raw_containers = self.docker_client.get_containers(all_containers=True)
        
        total_count = len(raw_containers)
        running_count = sum(1 for c in raw_containers if c.status == "running")
        stopped_count = total_count - running_count
        
        version_info = self.docker_client.get_version()
        docker_version = version_info.get("Version", "unknown")

        return SystemSummary(
            containers=total_count,
            running=running_count,
            stopped=stopped_count,
            docker_version=docker_version
        )

    def get_container_detail(self, container_id: str) -> ContainerDetail:
        """Mengambil detail mendalam satu kontainer spesifik tanpa duplikasi API publik."""
        container = self.docker_client.get_container(container_id)
        attrs = container.attrs

        return ContainerDetail(
            id=container.short_id,
            name=container.name.strip("/"),
            image=self._resolve_image_name(container),
            state=container.status,
            status=attrs.get("State", {}).get("Status", "unknown"),
            networks=self._resolve_networks(attrs),
            restart_policy=self._resolve_restart_policy(attrs),
            platform=attrs.get("Platform")
        )
