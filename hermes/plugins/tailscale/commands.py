import time
from plugins.tailscale.services.devices import DeviceService
from core.exceptions import HermesError

class TailscalePlugin:
    name = "tailscale"
    version = "1.0.0"
    description = "Tailscale mesh network infrastructure provider"
    status = "Ready"
    mode = "Read"

    def __init__(self, devices: DeviceService):
        self.devices_service = devices

    def execute(self, args: list[str]) -> None:
        if not args:
            print(f"Plugin: {self.name} (v{self.version}) - {self.description}")
            print("Usage: hermes tailscale <command> [args]")
            print("Commands: devices, health")
            return

        command = args[0]
        try:
            if command == "devices":
                self._handle_devices()
            elif command == "health":
                self._handle_health()
            else:
                print(f"Unknown Tailscale subcommand: '{command}'")
        except HermesError as e:
            print(f"Tailscale Operational Error: {str(e)}")

    def _handle_devices(self) -> None:
        devices = self.devices_service.list_devices()
        print(f"{'HOSTNAME':<25} {'ONLINE':<10} {'OS':<15} {'IP ADDRESSES'}")
        print("-" * 80)
        for d in devices:
            online_str = "✓ Yes" if d.online else "✗ No"
            primary_ip = d.addresses[0] if d.addresses else "no-ip"
            print(f"{d.hostname:<25} {online_str:<10} {d.os:<15} {primary_ip}")

    def _handle_health(self) -> None:
        print("Mengevaluasi koordinasi Tailscale Edge...")
        start_time = time.time()
        try:
            # Menggunakan jalur sirkuit utama yang sama, tanpa endpoint khusus
            devices = self.devices_service.list_devices()
            latency = int((time.time() - start_time) * 1000)
            
            online_count = sum(1 for d in devices if d.online)
            
            print("\nProvider : Tailscale Mesh Node")
            print(f"Status   : Online")
            print(f"Tailnet  : {self.devices_service.client.tailnet}")
            print(f"Devices  : {len(devices)} total ({online_count} online)")
            print(f"Latency  : {latency} ms")
        except Exception as e:
            print("\nProvider : Tailscale Mesh Node")
            print(f"Status   : Offline")
            print(f"Error    : {str(e)}")

    def ping(self) -> int:
        import time
        start = time.time()
        self.devices_service.list_devices()
        return int((time.time() - start) * 1000)
