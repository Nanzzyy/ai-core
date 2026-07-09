from dataclasses import dataclass

@dataclass(slots=True)
class TailDevice:
    """Kontrak representasi internal untuk perangkat di dalam jaringan Tailscale."""
    id: str
    hostname: str
    addresses: list[str]
    online: bool
    os: str
