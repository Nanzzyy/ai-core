from plugins.docker.api import DockerBackendClient
from plugins.docker.commands import DockerPlugin
from plugins.cloudflare.client import CloudflareClient
from plugins.cloudflare.commands import CloudflarePlugin
from plugins.cloudflare.tunnels import TunnelService
from plugins.cloudflare.dns import DNSService
from plugins.cloudflare.zones import ZoneService
from plugins.routeros.client import RouterOSClient
from plugins.routeros.commands import RouterOSPlugin
from plugins.routeros.services.identity import IdentityService
from plugins.routeros.services.interfaces import InterfaceService
from plugins.routeros.services.dhcp import DHCPService
from plugins.tailscale.client import TailscaleClient
from plugins.tailscale.services.devices import DeviceService
from plugins.tailscale.commands import TailscalePlugin

from plugins.ai.client import AICoreClient
from plugins.ai.backend import AIBackendAdapter
from plugins.ai.services.system import SystemService
from plugins.ai.commands import AICorePlugin
from core.automation import AutomationEngine
from core.registry import PluginRegistry

def load_plugins_into_registry(registry: PluginRegistry) -> list:
    """Membangun dan menyuntikkan dependensi silang lintas platform secara sirkular."""
    # Instansiasi awal provider transport
    docker_client = DockerBackendClient()
    docker_plugin = DockerPlugin(client=docker_client)
    
    cf_client = CloudflareClient()
    cf_tunnels = TunnelService(client=cf_client)
    cf_dns = DNSService(client=cf_client)
    cf_zones = ZoneService(client=cf_client)
    cloudflare_plugin = CloudflarePlugin(tunnels=cf_tunnels, dns=cf_dns, zones=cf_zones)
    
    router_client = RouterOSClient()
    router_identity = IdentityService(client=router_client)
    router_interfaces = InterfaceService(client=router_client)
    router_dhcp = DHCPService(client=router_client)
    routeros_plugin = RouterOSPlugin(identity=router_identity, interfaces=router_interfaces, dhcp=router_dhcp)
    
    ts_client = TailscaleClient()
    ts_devices = DeviceService(client=ts_client)
    tailscale_plugin = TailscalePlugin(devices=ts_devices)
    
    # Provider AI & Adaptor Penalaran
    ai_client = AICoreClient()
    ai_backend_adapter = AIBackendAdapter()
    ai_system = SystemService(client=ai_client, backend=ai_backend_adapter)
    ai_plugin = AICorePlugin(system=ai_system)
    
    # Daftarkan ke registri agar AutomationEngine bisa membaca seluruh sirkuit plugin aktif
    registry.register(docker_plugin)
    registry.register(cloudflare_plugin)
    registry.register(routeros_plugin)
    registry.register(tailscale_plugin)
    registry.register(ai_plugin)
    
    # Ikat AutomationEngine ke AI System Service untuk H10 Context Building
    automation = AutomationEngine(registry)
    ai_system.automation = automation
    
    return ai_plugin
