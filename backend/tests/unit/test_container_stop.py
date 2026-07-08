import pytest
from unittest.mock import MagicMock
from app.services.docker_service import DockerService
from app.schemas.docker import ActionStatus

def test_stop_container_already_stopped_idempotent():
    """Menguji bahwa jika status kontainer sudah 'exited', mutator stop tidak boleh dipanggil."""
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "exited"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.stop_container("abc1234")
    
    assert response.status == ActionStatus.SUCCESS
    assert "already stopped" in response.message
    mock_client.stop_container.assert_not_called()

def test_stop_container_success_execution():
    """Menguji bahwa jika kontainer statusnya 'running', mutator stop wajib dipanggil sekali."""
    mock_client = MagicMock()
    mock_container = MagicMock()
    mock_container.status = "running"
    mock_container.short_id = "abc1234"
    mock_container.name = "prod-api"
    mock_client.get_container.return_value = mock_container
    
    service = DockerService(docker_client=mock_client)
    response = service.stop_container("abc1234")
    
    assert response.status == ActionStatus.SUCCESS
    assert "successfully stopped" in response.message
    mock_client.stop_container.assert_called_once_with("abc1234")
