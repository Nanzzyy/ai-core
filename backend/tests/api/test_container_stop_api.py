import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers.docker import get_docker_service
from app.schemas.docker import ContainerActionResponse, ContainerAction, ActionStatus

class MockStopDockerService:
    def stop_container(self, container_id: str) -> ContainerActionResponse:
        return ContainerActionResponse(
            id=container_id,
            action=ContainerAction.STOP,
            status=ActionStatus.SUCCESS,
            message="stopped"
        )

@pytest.fixture
def client():
    app.dependency_overrides[get_docker_service] = lambda: MockStopDockerService()
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

def test_api_stop_container_success(client):
    response = client.post("/api/v1/docker/containers/exis123/stop")
    assert response.status_code == 200
    assert response.json()["action"] == "stop"
    assert response.json()["status"] == "success"
