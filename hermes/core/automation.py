import time
import json
import os
from typing import Dict, Tuple, List
from core.models import ProviderStatus, Incident
from core.notification.telegram import TelegramNotifier

class AutomationEngine:
    """Mesin penggerak utama untuk eksekusi alur kerja lintas provider dan manajemen state."""
    def __init__(self, registry):
        self.registry = registry
        self.notifier = TelegramNotifier()

    def collect_global_health(self) -> Dict[str, ProviderStatus]:
        global_report = {}
        for name, plugin in self.registry._plugins.items():
            if plugin.status == "Blocked":
                global_report[name] = ProviderStatus(name=name, state="blocked", latency_ms=0, message=plugin.description)
                continue
            try:
                if hasattr(plugin, 'ping'):
                    latency = plugin.ping()
                    global_report[name] = ProviderStatus(name=name, state="online", latency_ms=latency, message="All circuits operational")
                else:
                    global_report[name] = ProviderStatus(name=name, state="ready", latency_ms=0, message="Ready (No automated ping)")
            except Exception as e:
                global_report[name] = ProviderStatus(name=name, state="offline", latency_ms=0, message=str(e).split('\n')[0])
        return global_report

    def calculate_infrastructure_score(self, report: Dict[str, ProviderStatus]) -> int:
        total_weight = 0
        earned_points = 0
        for status in report.values():
            if status.state == "blocked": continue
            total_weight += 100
            if status.state in ["online", "ready"]: earned_points += 100
        return int((earned_points / total_weight) * 100) if total_weight > 0 else 100

    def take_snapshot(self) -> str:
        report = self.collect_global_health()
        score = self.calculate_infrastructure_score(report)
        snapshot_payload = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "overall_score": score,
            "providers": {name: {"state": status.state, "latency_ms": status.latency_ms, "message": status.message} for name, status in report.items()}
        }
        filename = f"/opt/ai-core/hermes/storage/snapshots/{time.strftime('%Y-%m-%d')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(snapshot_payload, f, indent=4)
        return filename

    def compare_snapshots(self, target_date: str) -> Tuple[Dict, int, int]:
        current_file = f"/opt/ai-core/hermes/storage/snapshots/{time.strftime('%Y-%m-%d')}.json"
        target_file = f"/opt/ai-core/hermes/storage/snapshots/{target_date}.json"
        if not os.path.exists(current_file): self.take_snapshot()
        if not os.path.exists(target_file):
            raise FileNotFoundError(f"Snapshot tanggal {target_date} tidak ditemukan di storage.")
        with open(current_file, "r") as f: current_data = json.load(f)
        with open(target_file, "r") as f: target_data = json.load(f)
        diff_results = {}
        for name in current_data["providers"].keys():
            curr_state = current_data["providers"][name]["state"]
            prev_state = target_data["providers"].get(name, {}).get("state", "unknown")
            if curr_state != prev_state:
                diff_results[name] = {"from": prev_state, "to": curr_state}
        return diff_results, current_data["overall_score"], target_data["overall_score"]

    def watch_and_alert(self) -> List[Incident]:
        """Memantau sirkuit aktif dan mengirimkan notifikasi ke Telegram jika terjadi insiden (RC1-Pivot)."""
        from core.logger import logger
        report = self.collect_global_health()
        incidents: List[Incident] = []
        
        for name, status in report.items():
            if status.state == "offline":
                code = "DOCKER_PORT_COOLIFY_REDIRECT" if ("302" in status.message or "Redirect" in status.message) else "TRANSPORT_TIMEOUT"
                incident = Incident(severity="critical", provider=name, code=code, message=status.message)
                incidents.append(incident)
                
                logger.critical(f"[{incident.code}] Pemicu insiden di {incident.provider}: {incident.message}")
                
                # Dorong alarm insiden ke HP secara real-time via Telegram Notifier
                self.notifier.send_incident_alert(incident)
                
        return incidents
