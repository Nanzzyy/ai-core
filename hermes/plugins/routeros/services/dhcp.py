from plugins.routeros.client import RouterOSClient
from plugins.routeros.models import RouterDHCPLease

class DHCPService:
    def __init__(self, client: RouterOSClient):
        self.client = client

    def fetch_leases(self) -> list[RouterDHCPLease]:
        """Menarik daftar penyewaan IP aktif dari DHCP Server MikroTik."""
        raw_data = self.client.call("/ip/dhcp-server/lease/print")
        
        leases = []
        for item in raw_data:
            leases.append(
                RouterDHCPLease(
                    address=item.get("address", "0.0.0.0"),
                    mac_address=item.get("mac-address", "00:00:00:00:00:00"),
                    status=item.get("status", "unknown"),
                    hostname=item.get("host-name", "unknown")  # Fallback jika string kosong atau None
                )
            )
        return leases
