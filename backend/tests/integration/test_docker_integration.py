import pytest
from app.services.docker_service import DockerService
from app.schemas.docker import ContainerSummary, ContainerSort, ContainerListQuery
from collections.abc import Sequence

pytestmark = pytest.mark.integration

def test_live_docker_service_returns_pydantic_objects():
    service = DockerService()
    query = ContainerListQuery(state=None, sort=ContainerSort.NAME, page=1, limit=20)
    summary = service.get_containers_summary(query)
    
    assert isinstance(summary, Sequence)
    if len(summary) > 0:
        VALID_STATES = {"created", "restarting", "running", "removing", "paused", "exited", "dead"}
        for container in summary:
            assert isinstance(container, ContainerSummary)
            assert container.id != ""
            assert container.name != ""
            assert container.state in VALID_STATES

def test_live_docker_service_system_stats():
    service = DockerService()
    stats = service.get_system_stats_summary()
    assert stats.containers >= 0
    assert stats.running >= 0
    assert stats.stopped >= 0
    assert isinstance(stats.docker_version, str)
