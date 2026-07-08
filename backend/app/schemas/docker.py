from collections.abc import Sequence
from dataclasses import dataclass
from enum import Enum
from fastapi import Query
from pydantic import BaseModel, ConfigDict

class ContainerSort(str, Enum):
    NAME = "name"
    STATE = "state"
    IMAGE = "image"

class ContainerState(str, Enum):
    RUNNING = "running"
    EXITED = "exited"
    CREATED = "created"
    PAUSED = "paused"

@dataclass(slots=True)
class ContainerListQuery:
    state: ContainerState | None = Query(None, description="Filter kontainer berdasarkan status operasional")
    sort: ContainerSort = Query(ContainerSort.NAME, description="Urutkan hasil berdasarkan field tertentu")
    page: int = Query(1, ge=1, description="Nomor halaman pagination")
    limit: int = Query(20, ge=1, le=100, description="Jumlah item per halaman")

class ContainerSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    name: str
    image: str
    state: str

class ContainerDetail(ContainerSummary):
    status: str
    networks: Sequence[str]
    restart_policy: str | None
    platform: str | None

class SystemSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    containers: int
    running: int
    stopped: int
    docker_version: str
