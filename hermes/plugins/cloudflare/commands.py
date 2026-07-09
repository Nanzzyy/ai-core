from plugins.cloudflare.tunnels import TunnelService
from plugins.cloudflare.dns import DNSService
from plugins.cloudflare.zones import ZoneService
from core.exceptions import HermesError

class CloudflarePlugin:
    name = "cloudflare"
    version = "1.2.0"
    description = "Cloudflare network and edge tunnel provider"
    status = "Ready"
    mode = "Read"

    def __init__(self, tunnels: TunnelService, dns: DNSService, zones: ZoneService):
        self.tunnels_service = tunnels
        self.dns_service = dns
        self.zones_service = zones

    def execute(self, args: list[str]) -> None:
        if not args:
            print(f"Plugin: {self.name} (v{self.version}) - {self.description}")
            print("Usage: hermes cloudflare <command> [args]")
            print("Commands: tunnels, dns, domains")
            return

        command = args[0]
        try:
            if command == "tunnels":
                self._handle_tunnels()
            elif command == "dns":
                self._handle_dns()
            elif command == "domains":
                self._handle_domains()
            else:
                print(f"Unknown Cloudflare subcommand: '{command}'")
        except HermesError as e:
            print(f"Cloudflare Operational Error: {str(e)}")

    def _handle_tunnels(self) -> None:
        tunnels = self.tunnels_service.fetch_tunnels()
        print(f"{'TUNNEL NAME':<25} {'UUID / ID':<40} {'STATUS':<15} {'CREATED AT':<25}")
        print("-" * 105)
        for t in tunnels:
            print(f"{t.name:<25} {t.id:<40} {t.status:<15} {t.created_at[:19]:<25}")

    def _handle_dns(self) -> None:
        records = self.dns_service.fetch_dns_records()
        print(f"{'TYPE':<10} {'NAME':<35} {'CONTENT':<45} {'PROXIED':<10}")
        print("-" * 100)
        for r in records:
            proxied_str = "✓ Yes" if r.proxied else "✗ No"
            content_summary = r.content if len(r.content) <= 42 else f"{r.content[:39]}..."
            print(f"{r.type:<10} {r.name:<35} {content_summary:<45} {proxied_str:<10}")

    def _handle_domains(self) -> None:
        zones = self.zones_service.fetch_zones()
        print(f"{'DOMAIN NAME':<30} {'ZONE ID':<40} {'STATUS':<15} {'PAUSED':<10}")
        print("-" * 95)
        for z in zones:
            print(f"{z.name:<30} {z.id:<40} {z.status:<15} {'✓ Yes' if z.paused else '✗ No':<10}")


    def ping(self) -> int:
        import time
        start = time.time()
        self.zones_service.fetch_zones()
        return int((time.time() - start) * 1000)
