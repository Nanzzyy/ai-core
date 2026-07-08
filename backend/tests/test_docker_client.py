import pytest
from app.integrations.docker_client import DockerIntegrationClient

def test_docker_client_connectivity():
    client = DockerIntegrationClient()
    # Menguji apakah ping mengembalikan True atau melempar error valid
    assert client.ping_daemon() is True

def test_docker_container_list_type():
    client = DockerIntegrationClient()
    containers = client.get_containers(all_containers=True)
    # Memastikan data kembalian berupa List murni
    assert isinstance(containers, list)
