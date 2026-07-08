import pytest
from unittest.mock import MagicMock
from app.services.docker_service import DockerService
from app.schemas.docker_logs import ContainerLogsQuery

def _create_service_with_mock_bytes(mock_bytes: bytes):
    """Helper untuk menyuntikkan emisi bytes mentah dari layer integrasi."""
    mock_client = MagicMock()
    mock_client.get_container_logs.return_value = mock_bytes
    return DockerService(docker_client=mock_client), mock_client

def test_service_logs_empty_bytes():
    """1. Memastikan b'' menghasilkan array kosong []."""
    service, mock_client = _create_service_with_mock_bytes(b"")
    query = ContainerLogsQuery()
    
    response = service.get_container_logs("container-1", query)
    
    assert response.lines == []
    assert response.container_id == "container-1"

def test_service_logs_single_line():
    """2. Memastikan b'hello' menghasilkan ['hello']."""
    service, mock_client = _create_service_with_mock_bytes(b"hello")
    query = ContainerLogsQuery()
    
    response = service.get_container_logs("container-1", query)
    
    assert response.lines == ["hello"]

def test_service_logs_multiple_lines():
    """3. Memastikan b'a\\nb\\nc\\n' menghasilkan ['a', 'b', 'c']."""
    service, mock_client = _create_service_with_mock_bytes(b"a\nb\nc\n")
    query = ContainerLogsQuery()
    
    response = service.get_container_logs("container-1", query)
    
    assert response.lines == ["a", "b", "c"]

def test_service_logs_invalid_utf8_replacement():
    """4. Memastikan byte rusak \\xff digantikan oleh karakter replacement secara aman."""
    service, mock_client = _create_service_with_mock_bytes(b"\xffhello")
    query = ContainerLogsQuery()
    
    response = service.get_container_logs("container-1", query)
    
    # Menggunakan escape sequence \ufffd untuk mengunci karakter  secara universal
    assert response.lines == ["\ufffdhello"]
