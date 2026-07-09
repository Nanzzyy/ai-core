from plugins.routeros.client import RouterOSClient
from plugins.routeros.models import RouterIdentity

class IdentityService:
    def __init__(self, client: RouterOSClient):
        self.client = client

    def fetch_identity(self) -> RouterIdentity:
        """Menarik nama identitas router dan mengembalikannya sebagai objek domain."""
        raw_data = self.client.call("/system/identity/print")
        if not raw_data:
            return RouterIdentity(name="Unknown-Router")
        
        # Ambil indeks pertama dari list response MikroTik
        return RouterIdentity(name=raw_data[0].get("name", "Unknown-Router"))
