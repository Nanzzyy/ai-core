import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers.docker import get_docker_service
from app.exceptions.docker import ContainerNotFoundError, DockerEngineUnavailableError
from app.schemas.docker import ContainerActionResponse, ContainerAction, ActionStatus

class MockAdvancedDockerService:
    def start_container(self, container_id: str) -> ContainerActionResponse:
        if container_id == "exis123":
            return ContainerActionResponse(id="exis123", action=ContainerAction.START, status=ActionStatus.SUCCESS, message="started")
        elif container_id == "missing123":
            raise ContainerNotFoundError(f"Container {container_id} tidak ditemukan.")
        elif container_id == "broken123":
            raise DockerEngineUnavailableError("Gagal menghubungi Docker Daemon.")
        return ContainerActionResponse(id=container_id, action=ContainerAction.START, status=ActionStatus.SUCCESS, message="started")

@pytest.fixture
def client():
    app.dependency_overrides[get_docker_service] = lambda: MockAdvancedDockerService()
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

def test_api_start_container_success(client):
    response = client.post("/api/v1/docker/containers/exis123/start")
    assert response.status_code == 200
    assert response.json()["status"] == "success"

def test_api_start_container_not_found(client):
    response = client.post("/api/v1/docker/containers/missing123/start")
    assert response.status_code == 404
    assert "tidak ditemukan" in response.json()["detail"]

def test_api_start_container_engine_down(client):
    response = client.post("/api/v1/docker/containers/broken123/start")
    assert response.status_code == 503
    assert "Gagal menghubungi Docker Daemon" in response.json()["detail"]
