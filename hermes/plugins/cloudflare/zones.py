from plugins.cloudflare.client import CloudflareClient
from plugins.cloudflare.models import CloudflareZone

class ZoneService:
    def __init__(self, client: CloudflareClient):
        self.client = client

    def fetch_zones(self) -> list[CloudflareZone]:
        """Menarik data Zone/Domain dan melakukan enkapsulasi mapping ke objek domain."""
        raw_data = self.client._get("/zones")
        result = raw_data.get("result", [])
        
        return [
            CloudflareZone(
                id=item["id"],
                name=item["name"],
                status=item["status"],
                paused=item["paused"]
            )
            for item in result
        ]
