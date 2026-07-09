from plugins.tailscale.client import TailscaleClient
from plugins.tailscale.models import TailDevice

class DeviceService:
    """Service untuk membaca daftar perangkat dalam Tailnet."""

    def __init__(self, client: TailscaleClient):
        self.client = client

    def list_devices(self) -> list[TailDevice]:
        """Menarik data mentah dan mentransformasikannya ke format objek domain."""
        payload = self.client._get(f"tailnet/{self.client.tailnet}/devices")
        
        devices: list[TailDevice] = []
        for item in payload.get("devices", []):
            devices.append(
                TailDevice(
                    id=item["id"],
                    hostname=item["hostname"],
                    addresses=item.get("addresses", []),
                    online=item.get("connectedToControl", False),
                    os=item.get("os", "unknown"),
                )
            )
        return devices
