from pydantic import BaseModel, Field
from datetime import datetime

class ContainerMetadataResponse(BaseModel):
    """Kontrak subset metadata kontainer yang dikurasi khusus untuk kebutuhan Hermes."""
    id: str = Field(description="ID unik kontainer (hash panjang).")
    name: str = Field(description="Nama resmi kontainer Docker.")
    image: str = Field(description="Nama dan tag image yang digunakan kontainer.")
    status: str = Field(description="Status siklus hidup kontainer saat ini.")
    created_at: datetime = Field(description="Waktu pembuatan kontainer dalam format datetime.")
    restart_policy: str | None = Field(default=None, description="Kebijakan restart kontainer.")
    networks: list[str] = Field(default_factory=list, description="Daftar nama jaringan yang terikat.")
    mounts: list[str] = Field(default_factory=list, description="Daftar target path penyimpanan volume.")
    labels: dict[str, str] = Field(default_factory=dict, description="Label metadata key-value.")
