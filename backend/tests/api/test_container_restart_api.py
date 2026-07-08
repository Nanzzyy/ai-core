import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers.docker import get_docker_service
from app.schemas.docker import ContainerActionResponse, ContainerAction, ActionStatus

class MockRestartDockerService:
    def restart_container(self, container_id: str) -> ContainerActionResponse:
        return ContainerActionResponse(
            id=container_id,
            action=ContainerAction.RESTART,
            status=ActionStatus.SUCCESS,
            message="restarted"
        )

@pytest.fixture
def client():
    app.dependency_overrides[get_docker_service] = lambda: MockRestartDockerService()
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

def test_api_restart_container_success(client):
    response = client.post("/api/v1/docker/containers/exis123/restart")
    assert response.status_code == 200
    assert response.json()["action"] == "restart"
    assert response.json()["status"] == "success"
