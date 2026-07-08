import pytest
from unittest.mock import MagicMock
from app.services.docker_service import DockerService
from app.schemas.docker import ContainerListQuery, ContainerSort, ContainerState, ActionStatus

class FakeContainer:
    def __init__(self, short_id: str, name: str, image_tags: list[str], status: str):
        self.short_id = short_id
        self.name = name
        self.status = status
        self.image = MagicMock()
        self.image.tags = image_tags
        self.image.short_id = f"mock-short-id-{short_id}"

@pytest.fixture
def fake_containers():
    return [
        FakeContainer("id1", "alpha-container", ["nginx:latest"], "running"),
        FakeContainer("id2", "gamma-container", ["redis:alpine"], "exited"),
        FakeContainer("id3", "beta-container", [], "running")
    ]

def test_service_filter_running(fake_containers):
    mock_client = MagicMock()
    mock_client.get_containers.return_value = fake_containers
    service = DockerService(docker_client=mock_client)
    query = ContainerListQuery(state=ContainerState.RUNNING, sort=ContainerSort.NAME, page=1, limit=10)
    result = service.get_containers_summary(query)
    assert len(result) == 2

def test_service_sorting_by_name(fake_containers):
    mock_client = MagicMock()
    mock_client.get_containers.return_value = fake_containers
    service = DockerService(docker_client=mock_client)
    query = ContainerListQuery(state=None, sort=ContainerSort.NAME, page=1, limit=10)
    result = service.get_containers_summary(query)
    assert result[0].name == "alpha-container"

def test_service_pagination_offset_calculation(fake_containers):
    mock_client = MagicMock()
    mock_client.get_containers.return_value = fake_containers
    service = DockerService(docker_client=mock_client)
    query = ContainerListQuery(state=None, sort=ContainerSort.NAME, page=2, limit=1)
    result = service.get_containers_summary(query)
    assert len(result) == 1
    assert result[0].name == "beta-container"

def test_start_container_already_running_idempotent():
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "running"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.start_container("abc1234")
    assert response.status == ActionStatus.SUCCESS
    assert "already running" in response.message
    mock_client.start_container.assert_not_called()

def test_start_container_success_execution():
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "exited"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.start_container("abc1234")
    assert response.status == ActionStatus.SUCCESS
    assert "successfully started" in response.message
    mock_client.start_container.assert_called_once_with("abc1234")
