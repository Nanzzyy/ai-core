from plugins.routeros.services.identity import IdentityService
from plugins.routeros.services.interfaces import InterfaceService
from plugins.routeros.services.dhcp import DHCPService
from core.exceptions import HermesError

class RouterOSPlugin:
    name = "router"
    version = "1.0.0"
    description = "Blocked (Waiting hardware: MikroTik RouterBOARD)"
    status = "Blocked"
    mode = "-"

    def __init__(self, identity: IdentityService, interfaces: InterfaceService, dhcp: DHCPService):
        self.identity_service = identity
        self.interfaces_service = interfaces
        self.dhcp_service = dhcp

    def execute(self, args: list[str]) -> None:
        if not args:
            print(f"Plugin: {self.name} (v{self.version}) - {self.description}")
            print("Usage: hermes router <command> [args]")
            print("Commands: identity, interfaces, dhcp")
            return

        command = args[0]
        try:
            if command == "identity":
                self._handle_identity()
            elif command == "interfaces":
                self._handle_interfaces()
            elif command == "dhcp":
                self._handle_dhcp()
            else:
                print(f"Unknown RouterOS subcommand: '{command}'")
        except HermesError as e:
            print(f"RouterOS Operational Error: {str(e)}")

    def _handle_identity(self) -> None:
        identity = self.identity_service.fetch_identity()
        print("RouterOS System Vector Identification:")
        print("-" * 40)
        print(f"Router Name : {identity.name}")

    def _handle_interfaces(self) -> None:
        interfaces = self.interfaces_service.fetch_interfaces()
        print(f"{'INTERFACE NAME':<25} {'TYPE':<15} {'MTU':<10} {'STATUS':<12} {'ADMIN'}")
        print("-" * 75)
        for i in interfaces:
            status = "✓ Running" if i.running else "✗ Down"
            admin = "Disabled" if i.disabled else "Enabled"
            print(f"{i.name:<25} {i.type:<15} {i.actual_mtu:<10} {status:<12} {admin}")

    def _handle_dhcp(self) -> None:
        leases = self.dhcp_service.fetch_leases()
        print(f"{'IP ADDRESS':<18} {'MAC ADDRESS':<20} {'STATUS':<12} {'HOSTNAME'}")
        print("-" * 70)
        for l in leases:
            print(f"{l.address:<18} {l.mac_address:<20} {l.status:<12} {l.hostname}")
