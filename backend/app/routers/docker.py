from fastapi import APIRouter, Depends, status
from app.services.docker_service import DockerService
from app.schemas.docker import (
    ContainerSummary, 
    SystemSummary, 
    ContainerDetail, 
    ContainerListQuery,
    ContainerActionResponse
)

router = APIRouter(prefix="/docker", tags=["Docker"])

_docker_service_instance = None

def get_docker_service() -> DockerService:
    global _docker_service_instance
    if _docker_service_instance is None:
        _docker_service_instance = DockerService()
    return _docker_service_instance

@router.get("/containers", response_model=list[ContainerSummary])
async def list_containers(
    query: ContainerListQuery = Depends(),
    service: DockerService = Depends(get_docker_service)
):
    return service.get_containers_summary(query)

@router.get("/containers/stats", response_model=SystemSummary)
async def get_system_stats(service: DockerService = Depends(get_docker_service)):
    return service.get_system_stats_summary()

@router.get("/containers/{container_id}", response_model=ContainerDetail)
async def get_container_detail(
    container_id: str,
    service: DockerService = Depends(get_docker_service)
):
    return service.get_container_detail(container_id)

@router.post(
    "/containers/{container_id}/start",
    response_model=ContainerActionResponse,
    status_code=status.HTTP_200_OK
)
async def start_container(
    container_id: str,
    service: DockerService = Depends(get_docker_service)
) -> ContainerActionResponse:
    """Memicu inisiasi state running pada kontainer secara idempoten."""
    return service.start_container(container_id)

@router.post(
    "/containers/{container_id}/stop",
    response_model=ContainerActionResponse,
    status_code=status.HTTP_200_OK
)
async def stop_container(
    container_id: str,
    service: DockerService = Depends(get_docker_service)
) -> ContainerActionResponse:
    """Memicu transisi state exited pada kontainer secara idempoten."""
    return service.stop_container(container_id)

@router.post(
    "/containers/{container_id}/restart",
    response_model=ContainerActionResponse,
    status_code=status.HTTP_200_OK
)
async def restart_container(
    container_id: str,
    service: DockerService = Depends(get_docker_service)
) -> ContainerActionResponse:
    """Memicu siklus graceful restart pada kontainer."""
    return service.restart_container(container_id)

@router.post("/containers/{container_id}/pause", response_model=ContainerActionResponse, status_code=status.HTTP_200_OK)
async def pause_container(container_id: str, service: DockerService = Depends(get_docker_service)):
    return service.pause_container(container_id)

@router.post("/containers/{container_id}/unpause", response_model=ContainerActionResponse, status_code=status.HTTP_200_OK)
async def unpause_container(container_id: str, service: DockerService = Depends(get_docker_service)):
    return service.unpause_container(container_id)


@router.post(
    "/containers/{container_id}/kill",
    response_model=ContainerActionResponse,
    status_code=status.HTTP_200_OK
)
async def kill_container(
    container_id: str,
    service: DockerService = Depends(get_docker_service)
) -> ContainerActionResponse:
    """Memicu penghentian paksa via SIGKILL secara idempoten."""
    return service.kill_container(container_id)
