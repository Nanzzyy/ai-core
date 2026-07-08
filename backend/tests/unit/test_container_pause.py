import pytest
from unittest.mock import MagicMock
from app.services.docker_service import DockerService
from app.schemas.docker import ActionStatus

def test_pause_container_already_paused_idempotent():
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "paused"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.pause_container("abc1234")
    
    assert response.status == ActionStatus.SUCCESS
    assert "already paused" in response.message
    mock_client.pause_container.assert_not_called()

def test_unpause_container_not_paused_idempotent():
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "running"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.unpause_container("abc1234")
    
    assert response.status == ActionStatus.SUCCESS
    assert "is not paused" in response.message
    mock_client.unpause_container.assert_not_called()
