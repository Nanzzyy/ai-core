import time
import os
import json
from plugins.ai.client import AICoreClient
from core.automation import AutomationEngine

class ContextBuilder:
    """Komponen pengumpul fakta infrastruktur murni tanpa LLM untuk dikonsumsi AI Reasoning (H10A)."""
    def __init__(self, automation: AutomationEngine):
        self.automation = automation

    def build_question_context(self, question: str) -> dict:
        """Merangkum visualisasi data ekosistem riil menjadi payload JSON murni."""
        health_report = self.automation.collect_global_health()
        active_incidents = self.automation.watch_and_alert()
        
        # Baca berkas snapshot terbaru jika eksis
        snapshot_file = f"/opt/ai-core/hermes/storage/snapshots/{time.strftime('%Y-%m-%d')}.json"
        latest_snapshot_data = {}
        if os.path.exists(snapshot_file):
            with open(snapshot_file, "r") as f:
                latest_snapshot_data = json.load(f)

        # Kemas fakta seutuhnya secara deterministik
        return {
            "question": question,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "infrastructure_score": self.automation.calculate_infrastructure_score(health_report),
            "doctor": {
                name: {
                    "status": status.state,
                    "message": status.message
                } for name, status in health_report.items()
            },
            "active_incidents": [inc.to_dict() for inc in active_incidents],
            "latest_snapshot": latest_snapshot_data
        }
