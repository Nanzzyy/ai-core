import logging
from app.integrations.docker_client import DockerIntegrationClient
from app.schemas.docker import (
    ContainerSummary, 
    SystemSummary, 
    ContainerDetail, 
    ContainerListQuery, 
    ContainerSort,
    ContainerActionResponse,
    ContainerAction,
    ActionStatus
)
from app.schemas.docker_logs import ContainerLogsQuery, ContainerLogsResponse


class DockerService:
    def __init__(self, docker_client: DockerIntegrationClient = None):
        self.docker_client = docker_client or DockerIntegrationClient()

    def _resolve_image_name(self, container) -> str:
        if container.image.tags:
            return container.image.tags[0]
        return container.image.short_id

    def get_containers_summary(self, query: ContainerListQuery) -> list[ContainerSummary]:
        raw_containers = self.docker_client.get_containers()
        
        if query.state:
            raw_containers = [c for c in raw_containers if c.status == query.state.value]

        if query.sort == ContainerSort.NAME:
            raw_containers.sort(key=lambda c: c.name)
        elif query.sort == ContainerSort.IMAGE:
            raw_containers.sort(key=lambda c: self._resolve_image_name(c))

        offset = (query.page - 1) * query.limit
        paginated = raw_containers[offset : offset + query.limit]

        return [
            ContainerSummary(
                id=c.short_id,
                name=c.name.strip("/"),
                image=self._resolve_image_name(c),
                state=c.status
            )
            for c in paginated
        ]

    def get_system_stats_summary(self) -> SystemSummary:
        raw_containers = self.docker_client.get_containers()
        running = sum(1 for c in raw_containers if c.status == "running")
        try:
            version = self.docker_client.client.version().get("Version", "unknown")
        except Exception:
            version = "unknown"
            
        return SystemSummary(
            containers=len(raw_containers),
            running=running,
            stopped=len(raw_containers) - running,
            docker_version=version
        )

    def get_container_detail(self, container_id: str) -> ContainerDetail:
        c = self.docker_client.get_container(container_id)
        networks = list(c.attrs.get("NetworkSettings", {}).get("Networks", {}).keys())
        restart_policy = c.attrs.get("HostConfig", {}).get("RestartPolicy", {}).get("Name", "no")
        platform = c.attrs.get("Platform", "linux")
        
        return ContainerDetail(
            id=c.short_id,
            name=c.name.strip("/"),
            image=self._resolve_image_name(c),
            state=c.status,
            status=c.status,
            networks=networks,
            restart_policy=restart_policy,
            platform=platform
        )

    def start_container(self, container_id: str) -> ContainerActionResponse:
        """Menjalankan container secara idempoten tanpa try/except lebar."""
        logger = logging.getLogger("app.docker.lifecycle")
        container = self.docker_client.get_container(container_id)
        
        if container.status == "running":
            logger.info("Container %s already running. Operation skipped.", container_id)
            return ContainerActionResponse(
                id=container.short_id,
                action=ContainerAction.START,
                status=ActionStatus.SUCCESS,
                message=f"Container '{container.name.strip('/')}' is already running."
            )
            
        self.docker_client.start_container(container_id)
        logger.info("Container %s successfully started.", container_id)
        
        return ContainerActionResponse(
            id=container.short_id,
            action=ContainerAction.START,
            status=ActionStatus.SUCCESS,
            message=f"Container '{container.name.strip('/')}' successfully started."
        )

    def stop_container(self, container_id: str) -> ContainerActionResponse:
        """Menghentikan container secara idempoten (skip jika sudah mati)."""
        logger = logging.getLogger("app.docker.lifecycle")
        container = self.docker_client.get_container(container_id)
        
        # Proteksi Idempotensi: Jika sudah mati, langsung return sukses
        if container.status in {"exited", "created"}:
            logger.info("Container %s already stopped. Operation skipped.", container_id)
            return ContainerActionResponse(
                id=container.short_id,
                action=ContainerAction.STOP,
                status=ActionStatus.SUCCESS,
                message=f"Container '{container.name.strip('/')}' is already stopped."
            )
            
        self.docker_client.stop_container(container_id)
        logger.info("Container %s successfully stopped.", container_id)
        
        return ContainerActionResponse(
            id=container.short_id,
            action=ContainerAction.STOP,
            status=ActionStatus.SUCCESS,
            message=f"Container '{container.name.strip('/')}' successfully stopped."
        )


    def restart_container(self, container_id: str) -> ContainerActionResponse:
        """Memicu siklus restart pada kontainer."""
        logger = logging.getLogger("app.docker.lifecycle")
        container = self.docker_client.get_container(container_id)
        
        self.docker_client.restart_container(container_id)
        logger.info("Container %s successfully restarted.", container_id)
        
        return ContainerActionResponse(
            id=container.short_id,
            action=ContainerAction.RESTART,
            status=ActionStatus.SUCCESS,
            message=f"Container '{container.name.strip('/')}' successfully restarted."
        )

    def pause_container(self, container_id: str) -> ContainerActionResponse:
        """Menunda kontainer secara idempoten (skip jika sudah paused)."""
        logger = logging.getLogger("app.docker.lifecycle")
        container = self.docker_client.get_container(container_id)
        
        if container.status == "paused":
            logger.info("Container %s already paused. Operation skipped.", container_id)
            return ContainerActionResponse(
                id=container.short_id, action=ContainerAction.PAUSE,
                status=ActionStatus.SUCCESS, message=f"Container '{container.name.strip('/')}' is already paused."
            )
            
        self.docker_client.pause_container(container_id)
        logger.info("Container %s successfully paused.", container_id)
        return ContainerActionResponse(
            id=container.short_id, action=ContainerAction.PAUSE,
            status=ActionStatus.SUCCESS, message=f"Container '{container.name.strip('/')}' successfully paused."
        )

    def unpause_container(self, container_id: str) -> ContainerActionResponse:
        """Melanjutkan kontainer secara idempoten (skip jika tidak paused)."""
        logger = logging.getLogger("app.docker.lifecycle")
        container = self.docker_client.get_container(container_id)
        
        if container.status != "paused":
            logger.info("Container %s is not paused. Operation skipped.", container_id)
            return ContainerActionResponse(
                id=container.short_id, action=ContainerAction.UNPAUSE,
                status=ActionStatus.SUCCESS, message=f"Container '{container.name.strip('/')}' is not paused."
            )
            
        self.docker_client.unpause_container(container_id)
        logger.info("Container %s successfully unpaused.", container_id)
        return ContainerActionResponse(
            id=container.short_id, action=ContainerAction.UNPAUSE,
            status=ActionStatus.SUCCESS, message=f"Container '{container.name.strip('/')}' successfully unpaused back to running."
        )

    def kill_container(self, container_id: str) -> ContainerActionResponse:
        """Menghentikan container secara paksa dengan aturan idempoten (skip jika sudah tidak aktif)."""
        logger = logging.getLogger("app.docker.lifecycle")
        container = self.docker_client.get_container(container_id)
        
        if container.status in {"exited", "created"}:
            logger.info("Container %s is already inactive. Operation skipped.", container_id)
            return ContainerActionResponse(
                id=container.short_id, action=ContainerAction.KILL,
                status=ActionStatus.SUCCESS, message=f"Container '{container.name.strip('/')}' is not active."
            )
            
        self.docker_client.kill_container(container_id)
        logger.info("Container %s forcefully killed.", container_id)
        return ContainerActionResponse(
            id=container.short_id, action=ContainerAction.KILL,
            status=ActionStatus.SUCCESS, message=f"Container '{container.name.strip('/')}' forcefully killed via SIGKILL."
        )
    
    def get_container_logs(self, container_id: str, query: ContainerLogsQuery) -> ContainerLogsResponse:
        """Mengambil log mentah dari klien integrasi dan mentransformasikannya secara aman."""
        raw_bytes = self.docker_client.get_container_logs(
            container_id=container_id,
            tail=query.tail,
            stdout=query.stdout,
            stderr=query.stderr,
            timestamps=query.timestamps
        )
        
        # Eksekusi aturan bisnis ketahanan encoding & pemotongan baris sesuai instruksi Tech Lead
        decoded_text = raw_bytes.decode("utf-8", errors="replace")
        log_lines = decoded_text.splitlines()
        
        return ContainerLogsResponse(
            container_id=container_id,
            lines=log_lines
        )
