import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers.docker import get_docker_service
from app.schemas.docker import ContainerSummary, SystemSummary, ContainerDetail

pytestmark = pytest.mark.api

class MockDockerService:
    def get_containers_summary(self):
        return [
            ContainerSummary(id="abc123456789", name="mock-app", image="nginx:alpine", state="running")
        ]

    def get_system_stats_summary(self):
        return SystemSummary(containers=1, running=1, stopped=0, docker_version="26.0.0-mock")

    def get_container_detail(self, container_id: str):
        # Mengembalikan objek mock detail untuk simulasi isolasi API
        return ContainerDetail(
            id=container_id,
            name="mock-app-detailed",
            image="nginx:alpine",
            state="running",
            status="running",
            networks=["bridge", "ai-core"],
            restart_policy="unless-stopped",
            platform="linux"
        )

def get_mock_docker_service():
    return MockDockerService()

@pytest.fixture
def client():
    app.dependency_overrides[get_docker_service] = get_mock_docker_service
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

def test_api_endpoint_list_containers_contract(client):
    response = client.get("/api/v1/docker/containers")
    assert response.status_code == 200
    json_data = response.json()
    assert isinstance(json_data, list)
    assert json_data[0]["name"] == "mock-app"

def test_api_endpoint_get_system_status_contract(client):
    response = client.get("/api/v1/docker/system")
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["containers"] == 1

def test_api_endpoint_get_container_detail_contract(client):
    """Menguji pemenuhan kontrak respons model detail kontainer (TASK-004)."""
    target_id = "abc123456789"
    response = client.get(f"/api/v1/docker/containers/{target_id}")
    assert response.status_code == 200
    
    json_data = response.json()
    assert json_data["id"] == target_id
    assert json_data["name"] == "mock-app-detailed"
    assert "networks" in json_data
    assert isinstance(json_data["networks"], list)

def test_openapi_schema_contains_docker_contracts(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    
    openapi_spec = response.json()
    paths = openapi_spec.get("paths", {})
    
    assert "/api/v1/docker/containers" in paths
    assert "/api/v1/docker/system" in paths
    # Validasi bahwa endpoint baru otomatis terdaftar di dokumentasi OpenAPI
    assert "/api/v1/docker/containers/{container_id}" in paths
