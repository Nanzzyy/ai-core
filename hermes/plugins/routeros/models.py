from dataclasses import dataclass

@dataclass(slots=True)
class RouterIdentity:
    """Kontrak representasi identitas sistem MikroTik."""
    name: str

@dataclass(slots=True)
class RouterInterface:
    """Kontrak representasi data interface fisik/virtual."""
    name: str
    type: str
    actual_mtu: int
    running: bool
    disabled: bool

@dataclass(slots=True)
class RouterDHCPLease:
    """Kontrak representasi data penyewaan IP aktif (DHCP Lease)."""
    address: str
    mac_address: str
    status: str
    hostname: str = "unknown"  # Default karena tidak semua device mengirim hostname
