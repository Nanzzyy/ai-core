import pytest
from unittest.mock import MagicMock
from app.services.docker_service import DockerService
from app.schemas.docker import ActionStatus

def test_kill_container_already_inactive_idempotent():
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "exited"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.kill_container("abc1234")
    
    assert response.status == ActionStatus.SUCCESS
    assert "is not active" in response.message
    mock_client.kill_container.assert_not_called()

def test_kill_container_success_execution():
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "running"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.kill_container("abc1234")
    
    assert response.status == ActionStatus.SUCCESS
    assert "forcefully killed" in response.message
    mock_client.kill_container.assert_called_once_with("abc1234")
