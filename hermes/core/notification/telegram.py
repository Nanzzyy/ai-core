import httpx
from core.settings import settings
from core.logger import logger
from core.models import Incident

class TelegramNotifier:
    """Kurir notifikasi terisolasi untuk Telegram API Observability Layer (RC1-Pivot)."""
    def __init__(self):
        self.token = settings.telegram_token
        self.chat_id = settings.telegram_chat_id
        self.base_url = f"https://api.telegram.org/bot{self.token}/sendMessage"

    def send_incident_alert(self, incident: Incident) -> bool:
        """Mengirimkan visualisasi insiden kritis terstruktur langsung ke HP."""
        if not self.token or not self.chat_id:
            logger.warning("Telegram Notifier dilewati: Token atau Chat ID kosong di .env")
            return False

        # Desain visualisasi pesan agar informatif sesuai arah Tech Lead
        icon = "🚨" if incident.severity == "critical" else "⚠️"
        message_text = (
            f"{icon} *Hermes Alert Engine*\n\n"
            f"*Provider* : `{incident.provider.upper()}`\n"
            f"*Status*   : {incident.severity.upper()}\n"
            f"*Code*     : `{incident.code}`\n"
            f"*Time*     : {incident.detected_at}\n\n"
            f"*Reason*   :\n`{incident.message}`\n\n"
            f"💡 _Rekomendasi: Periksa kondisi service via SSH_."
        )

        payload = {
            "chat_id": self.chat_id,
            "text": message_text,
            "parse_mode": "Markdown"
        }

        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.post(self.base_url, json=payload)
                response.raise_for_status()
                return True
        except Exception as e:
            logger.error(f"Gagal mengirimkan alert ke Telegram: {str(e)}")
            return False
