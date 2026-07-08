from pydantic import BaseModel, Field, model_validator
from typing import Self

class ContainerLogsQuery(BaseModel):
    """Parameter query ketat untuk kustomisasi pembacaan log kontainer."""
    tail: int = Field(
        default=100, 
        ge=1, 
        le=5000, 
        description="Jumlah baris log terakhir (Maksimal 5000 baris)."
    )
    stdout: bool = Field(default=True, description="Sertakan standard output.")
    stderr: bool = Field(default=True, description="Sertakan standard error.")
    timestamps: bool = Field(default=False, description="Sertakan timestamp Docker.")

    @model_validator(mode="after")
    def validate_at_least_one_stream_active(self) -> Self:
        """Memastikan invariant bisnis: Minimal salah satu stream (stdout/stderr) harus aktif."""
        if not self.stdout and not self.stderr:
            raise ValueError("Klien harus memilih minimal salah satu stream: stdout=true atau stderr=true.")
        return self
        
class LogLine(BaseModel):
    """Model baris log terbungkus untuk mencegah breaking change kontrak array di masa depan."""
    message: str

class ContainerLogsResponse(BaseModel):
    """Kontrak respons standar untuk pembacaan log non-streaming (snapshot)."""
    container_id: str
    lines: list[LogLine]
