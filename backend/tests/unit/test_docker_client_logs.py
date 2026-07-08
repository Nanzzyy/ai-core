import pytest
from unittest.mock import MagicMock
from app.integrations.docker_client import DockerIntegrationClient

def test_client_get_logs_delegation_contract():
    """Memastikan integration client murni mendelegasikan tugas ke get_container dan logs()."""
    client = DockerIntegrationClient()
    
    mock_container = MagicMock()
    mock_container.logs.return_value = b"2026-07-08T18:00:00Z System OK"
    client.get_container = MagicMock(return_value=mock_container)
    
    result = client.get_container_logs(
        container_id="abc1234", tail=50, stdout=True, stderr=True, timestamps=False
    )
    
    assert isinstance(result, bytes)
    assert b"System OK" in result
    client.get_container.assert_called_once_with("abc1234")
    mock_container.logs.assert_called_once_with(
        tail=50, stdout=True, stderr=True, timestamps=False, stream=False
    )

def test_client_get_logs_parameter_pass_through():
    """Memastikan variasi nilai parameter query diteruskan secara utuh tanpa modifikasi."""
    client = DockerIntegrationClient()
    
    mock_container = MagicMock()
    client.get_container = MagicMock(return_value=mock_container)
    
    # Uji dengan membalik kondisi kombinasi boolean parameter
    client.get_container_logs(
        container_id="xyz789", tail=1, stdout=False, stderr=True, timestamps=True
    )
    
    mock_container.logs.assert_called_once_with(
        tail=1, stdout=False, stderr=True, timestamps=True, stream=False
    )
