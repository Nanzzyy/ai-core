from plugins.cloudflare.client import CloudflareClient
from plugins.cloudflare.models import CloudflareTunnel

class TunnelService:
    def __init__(self, client: CloudflareClient):
        self.client = client

    def fetch_tunnels(self) -> list[CloudflareTunnel]:
        """Menarik data tunnel dan melakukan enkapsulasi mapping ke objek domain."""
        raw_data = self.client._get(f"/accounts/{self.client.account_id}/tunnels")
        result = raw_data.get("result", [])
        
        return [
            CloudflareTunnel(
                id=item["id"],
                name=item["name"],
                status=item["status"],
                created_at=item["created_at"]
            )
            for item in result
        ]
