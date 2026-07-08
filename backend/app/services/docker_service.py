from typing import List, Optional
from collections.abc import Sequence, Mapping
from typing import Any
from enum import Enum
import docker
from app.integrations.docker_client import DockerIntegrationClient
from app.schemas.docker import (
    ContainerSummary, 
    SystemSummary, 
    ContainerDetail, 
    ContainerListQuery, 
    ContainerSort
)

class DockerService:
    def __init__(self, docker_client: Optional[DockerIntegrationClient] = None):
        self.docker_client = docker_client or DockerIntegrationClient()

    def _resolve_image_name(self, container: docker.models.containers.Container) -> str:
        """Helper private untuk mengekstrak identitas nama image."""
        tags = container.image.tags
        if tags:
            return tags[0]
        return container.image.short_id

    def _resolve_networks(self, attrs: Mapping[str, Any]) -> list[str]:
        """Helper private untuk mengekstrak seluruh nama network yang terikat."""
        network_settings = attrs.get("NetworkSettings", {})
        networks = network_settings.get("Networks", {})
        return list(networks.keys()) if networks else []

    def _resolve_restart_policy(self, attrs: Mapping[str, Any]) -> str | None:
        """Helper private untuk mengekstrak nama kebijakan restart."""
        host_config = attrs.get("HostConfig", {})
        restart_policy = host_config.get("RestartPolicy", {})
        policy_name = restart_policy.get("Name")
        return policy_name if policy_name else None

    def get_containers_summary(self, query: ContainerListQuery | None = None) -> Sequence[ContainerSummary]:
        """Mengambil daftar kontainer.
        
        Alur Eksekusi: Filtering -> Sorting -> Pagination Slicing.
        """
        raw_containers = self.docker_client.get_containers(all_containers=True)
        formatted_containers = [
            ContainerSummary(
                id=container.short_id,
                name=container.name.strip("/"),
                image=self._resolve_image_name(container),
                state=container.status
            )
            for container in raw_containers
        ]

        if query is None:
            return formatted_containers

        # 1. Filtering (Pembersihan via objek Query FastAPI)
        state_val = query.state
        if hasattr(state_val, "default") and not isinstance(state_val, Enum):
            state_val = None if state_val.default is ... else state_val.default

        if state_val is not None:
            target_state = state_val.value if isinstance(state_val, Enum) else state_val
            formatted_containers = [c for c in formatted_containers if c.state == target_state]

        # 2. Sorting via Mapping Strategy (Anti Rantai if/elif)
        sort_val = query.sort
        if hasattr(sort_val, "default") and not isinstance(sort_val, Enum):
            sort_val = ContainerSort.NAME

        sort_keys = {
            ContainerSort.NAME: lambda c: c.name,
            ContainerSort.STATE: lambda c: c.state,
            ContainerSort.IMAGE: lambda c: c.image,
        }
        formatted_containers = sorted(formatted_containers, key=sort_keys[sort_val])

        # 3. Pagination Slicing dengan Immutable Offset Style
        page_val = query.page.default if hasattr(query.page, "default") else query.page
        limit_val = query.limit.default if hasattr(query.limit, "default") else query.limit

        offset = (page_val - 1) * limit_val
        return formatted_containers[offset : offset + limit_val]

    def get_system_stats_summary(self) -> SystemSummary:
        """Mengagregasi status sistem Docker Engine global."""
        raw_containers = self.docker_client.get_containers(all_containers=True)
        
        total_count = len(raw_containers)
        running_count = sum(1 for c in raw_containers if c.status == "running")
        stopped_count = total_count - running_count
        
        version_info: Mapping[str, Any] = self.docker_client.get_version()
        docker_version = version_info.get("Version", "unknown")

        return SystemSummary(
            containers=total_count,
            running=running_count,
            stopped=stopped_count,
            docker_version=docker_version
        )

    def get_container_detail(self, container_id: str) -> ContainerDetail:
        """Mengambil detail mendalam satu kontainer spesifik."""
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
