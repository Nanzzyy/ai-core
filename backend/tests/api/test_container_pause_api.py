import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers.docker import get_docker_service
from app.schemas.docker import ContainerActionResponse, ContainerAction, ActionStatus

class MockPauseDockerService:
    def pause_container(self, container_id: str) -> ContainerActionResponse:
        return ContainerActionResponse(id=container_id, action=ContainerAction.PAUSE, status=ActionStatus.SUCCESS, message="paused")
    def unpause_container(self, container_id: str) -> ContainerActionResponse:
        return ContainerActionResponse(id=container_id, action=ContainerAction.UNPAUSE, status=ActionStatus.SUCCESS, message="unpaused")

@pytest.fixture
def client():
    app.dependency_overrides[get_docker_service] = lambda: MockPauseDockerService()
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

def test_api_pause_container_success(client):
    response = client.post("/api/v1/docker/containers/exis123/pause")
    assert response.status_code == 200
    assert response.json()["action"] == "pause"

def test_api_unpause_container_success(client):
    response = client.post("/api/v1/docker/containers/exis123/unpause")
    assert response.status_code == 200
    assert response.json()["action"] == "unpause"
