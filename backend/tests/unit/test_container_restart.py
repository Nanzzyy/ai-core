import pytest
from unittest.mock import MagicMock
from app.services.docker_service import DockerService
from app.schemas.docker import ActionStatus

def test_restart_container_success_execution():
    """Menguji bahwa metode restart memicu mutator SDK tepat satu kali."""
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "running"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.restart_container("abc1234")
    
    assert response.status == ActionStatus.SUCCESS
    assert "successfully restarted" in response.message
    mock_client.restart_container.assert_called_once_with("abc1234")
