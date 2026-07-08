import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers.docker import get_docker_service
from app.schemas.docker import ContainerLogsResponse

class MockLogsDockerService:
    def get_container_logs(self, container_id: str, query) -> ContainerLogsResponse:
        return ContainerLogsResponse(
            container_id=container_id,
            lines=["mock line 1", "mock line 2"]
        )

@pytest.fixture
def client():
    app.dependency_overrides[get_docker_service] = lambda: MockLogsDockerService()
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

def test_api_get_logs_contract_success(client):
    """Memastikan endpoint mengembalikan status 200 dan format respons DTO sesuai."""
    response = client.get("/api/v1/docker/containers/container-123/logs?tail=10")
    assert response.status_code == 200
    
    data = response.json()
    assert data["container_id"] == "container-123"
    assert isinstance(data["lines"], list)
    assert len(data["lines"]) == 2
    assert data["lines"][0] == "mock line 1"
