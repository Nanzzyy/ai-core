from fastapi import APIRouter, Depends, status
from typing import List
from functools import lru_cache
from app.schemas.docker import ContainerSummary, SystemSummary, ContainerDetail
from app.integrations.docker_client import DockerIntegrationClient
from app.services.docker_service import DockerService

router = APIRouter(
    prefix="/docker",
    tags=["docker"]
)

@lru_cache
def get_docker_client() -> DockerIntegrationClient:
    """Singleton provider untuk DockerIntegrationClient karena thread-safe."""
    return DockerIntegrationClient()

def get_docker_service(
    client: DockerIntegrationClient = Depends(get_docker_client)
) -> DockerService:
    """Membangun dependency graph lengkap secara berlapis."""
    return DockerService(docker_client=client)

@router.get(
    "/containers", 
    response_model=List[ContainerSummary],
    status_code=status.HTTP_200_OK
)
async def list_containers(
    service: DockerService = Depends(get_docker_service)
) -> List[ContainerSummary]:
    """Mengambil representasi ringkas seluruh kontainer."""
    return service.get_containers_summary()

@router.get(
    "/system", 
    response_model=SystemSummary,
    status_code=status.HTTP_200_OK
)
async def get_system_status(
    service: DockerService = Depends(get_docker_service)
) -> SystemSummary:
    """Mengambil status agregasi global dari Docker Engine host."""
    return service.get_system_stats_summary()
# TAMBAHKAN ENDPOINT INI DI BARIS PALING BAWAH FILE app/routers/docker.py

@router.get(
    "/containers/{container_id}",
    response_model=ContainerDetail,
    status_code=status.HTTP_200_OK
)
async def get_container_detail(
    container_id: str,
    service: DockerService = Depends(get_docker_service)
) -> ContainerDetail:
    """Mengambil rincian spesifik dan mendalam dari satu kontainer berdasarkan ID atau Nama."""
    return service.get_container_detail(container_id)
