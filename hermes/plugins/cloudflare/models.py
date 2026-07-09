from dataclasses import dataclass

@dataclass(slots=True)
class CloudflareTunnel:
    """Kontrak ketat representasi Cloudflare Argo Tunnel."""
    id: str
    name: str
    status: str
    created_at: str

@dataclass(slots=True)
class CloudflareDNSRecord:
    """Kontrak representasi data DNS Record."""
    type: str
    name: str
    content: str
    proxied: bool

@dataclass(slots=True)
class CloudflareZone:
    """Kontrak representasi data Domain/Zone."""
    id: str
    name: str
    status: str
    paused: bool
