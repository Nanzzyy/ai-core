import os
from librouteros import connect
from librouteros.exceptions import LibRouterosError
from core.exceptions import ProviderUnavailableError

class RouterOSClient:
    """Transport Layer murni untuk membuka koneksi socket API ke MikroTik."""
    def __init__(self):
        self.host = os.getenv("HERMES_ROUTER_HOST")
        self.port = int(os.getenv("HERMES_ROUTER_PORT", "8728"))
        self.user = os.getenv("HERMES_ROUTER_USER")
        self.password = os.getenv("HERMES_ROUTER_PASSWORD")

        if not self.host or not self.user or not self.password:
            raise ProviderUnavailableError("Kredensial MikroTik (Host/User/Password) tidak lengkap di .env")

        self._api = None

    def connect(self) -> None:
        """Membuka koneksi soket API sinkron ke RouterOS."""
        if self._api is not None:
            return
        try:
            self._api = connect(
                host=self.host,
                username=self.user,
                password=self.password,
                port=self.port
            )
        except LibRouterosError as e:
            self._api = None
            raise ProviderUnavailableError(f"Gagal membuka koneksi soket API MikroTik: {str(e)}")
        except Exception as e:
            self._api = None
            raise ProviderUnavailableError(f"Network Socket Error: {str(e)}")

    def close(self) -> None:
        """Menutup koneksi API secara aman."""
        self._api = None

    def call(self, path: str, **kwargs) -> list:
        """Mengeksekusi perintah mentah ke API MikroTik menggunakan selektor path resmi."""
        self.connect()
        try:
            # Bersihkan slash awal/akhir dan pecah segmen perintahnya
            # Contoh: /system/identity/print -> namespace: "system/identity", cmd: "print"
            parts = [p for p in path.strip("/").split("/") if p]
            if not parts:
                return []
                
            cmd_name = parts[-1]               # "print"
            ns_path = "/".join(parts[:-1])     # "system/identity"
            
            # librouteros mengakses jalur via api.path("system/identity")
            target_path = self._api.path(ns_path)
            # Ambil method perintah akhirnya (misal: .print)
            cmd_callable = getattr(target_path, cmd_name)
            
            return list(cmd_callable(**kwargs))
        except LibRouterosError as e:
            raise ProviderUnavailableError(f"RouterOS API Execution Failure pada rute {path}: {str(e)}")
        except AttributeError:
            raise ProviderUnavailableError(f"Rute perintah RouterOS tidak valid: '{path}'")
