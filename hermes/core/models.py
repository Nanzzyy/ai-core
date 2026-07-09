from dataclasses import dataclass
import time

@dataclass(slots=True)
class ProviderStatus:
    """Objek tunggal terpadu untuk representasi diagnostic report (H7.5B)."""
    name: str
    state: str       # "online", "offline", "blocked"
    latency_ms: int
    message: str

@dataclass(slots=True)
class Incident:
    """Objek insiden terstruktur murni untuk konsumsi mesin otomasi dan AI (H10E)."""
    severity: str    # "critical", "warning"
    provider: str    # "docker", "cloudflare", etc.
    code: str        # "DOCKER_302_REDIRECT", "NETWORK_TIMEOUT", etc.
    message: str
    detected_at: str = None

    def __post_init__(self):
        if self.detected_at is None:
            self.detected_at = time.strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self) -> dict:
        return {
            "severity": self.severity,
            "provider": self.provider,
            "code": self.code,
            "message": self.message,
            "detected_at": self.detected_at
        }
