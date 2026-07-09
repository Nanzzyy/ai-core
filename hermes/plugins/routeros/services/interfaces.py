from plugins.routeros.client import RouterOSClient
from plugins.routeros.models import RouterInterface

class InterfaceService:
    def __init__(self, client: RouterOSClient):
        self.client = client

    def fetch_interfaces(self) -> list[RouterInterface]:
        """Menarik seluruh interface aktif dan melakukan enkapsulasi objek domain."""
        raw_data = self.client.call("/interface/print")
        
        interfaces = []
        for item in raw_data:
            # Mengonversi string representation boolean MikroTik jika diperlukan
            running = item.get("running")
            disabled = item.get("disabled")
            
            interfaces.append(
                RouterInterface(
                    name=item.get("name", "unknown"),
                    type=item.get("type", "unknown"),
                    actual_mtu=int(item.get("actual-mtu", 1500)),
                    running=running if isinstance(running, bool) else str(running).lower() == "true",
                    disabled=disabled if isinstance(disabled, bool) else str(disabled).lower() == "true"
                )
            )
        return interfaces
