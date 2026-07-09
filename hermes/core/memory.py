import json
import os
import time
from typing import List, Dict

class ConversationMemory:
    """Mesin pengelola memori persisten berbasis file JSON untuk penalaran jangka panjang (H10D)."""
    def __init__(self, memory_path: str = "/opt/ai-core/hermes/storage/memory/history.json"):
        self.memory_path = memory_path
        self._ensure_storage_exists()

    def _ensure_storage_exists(self):
        os.makedirs(os.path.dirname(self.memory_path), exist_ok=True)
        if not os.path.exists(self.memory_path):
            with open(self.memory_path, "w", encoding="utf-8") as f:
                json.dump([], f)

    def load_recent_history(self, limit: int = 5) -> List[Dict]:
        """Memuat riwayat percakapan terakhir untuk ditambahkan ke context builder."""
        try:
            with open(self.memory_path, "r", encoding="utf-8") as f:
                history = json.load(f)
                return history[-limit:]
        except Exception:
            return []

    def save_turn(self, question: str, context: dict, answer: str) -> None:
        """Mengunci satu rotasi interaksi ke dalam database memori lokal."""
        try:
            with open(self.memory_path, "r", encoding="utf-8") as f:
                history = json.load(f)
                
            # Bersihkan payload context JSON dari data snapshot yang terlalu gemuk sebelum disimpan
            clean_context = {k: v for k, v in context.items() if k != "latest_snapshot"}
            
            new_turn = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "question": question,
                "context_summary": clean_context,
                "answer": answer
            }
            
            history.append(new_turn)
            
            with open(self.memory_path, "w", encoding="utf-8") as f:
                json.dump(history, f, indent=4)
        except Exception as e:
            from core.logger import logger
            logger.error(f"Gagal mengamankan siklus memori percakapan: {str(e)}")
