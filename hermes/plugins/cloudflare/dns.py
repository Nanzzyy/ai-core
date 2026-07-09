from plugins.cloudflare.client import CloudflareClient
from plugins.cloudflare.models import CloudflareDNSRecord
from core.exceptions import ProviderUnavailableError

class DNSService:
    def __init__(self, client: CloudflareClient):
        self.client = client

    def fetch_dns_records(self) -> list[CloudflareDNSRecord]:
        """Menarik data DNS Record dan melakukan enkapsulasi mapping ke objek domain."""
        if not self.client.zone_id:
            raise ProviderUnavailableError("HERMES_CF_ZONE_ID wajib diisi di .env untuk membaca DNS.")
            
        raw_data = self.client._get(f"/zones/{self.client.zone_id}/dns_records")
        result = raw_data.get("result", [])
        
        return [
            CloudflareDNSRecord(
                type=item["type"],
                name=item["name"],
                content=item["content"],
                proxied=item["proxied"]
            )
            for item in result
        ]
