from plugins.ai.client import AICoreClient
from plugins.ai.backend import AIBackendAdapter
from plugins.ai.services.context import ContextBuilder
from core.prompt import PromptBuilder
from core.memory import ConversationMemory
from plugins.ai.models import AICoreHealth

class SystemService:
    """Layanan bisnis terpadu untuk mengelola status operasional, memori, dan AI Reasoning (H10)."""
    def __init__(self, client: AICoreClient, backend: AIBackendAdapter, automation_engine=None):
        self.client = client
        self.backend = backend
        self.automation = automation_engine
        self.memory = ConversationMemory()

    def check_health(self) -> AICoreHealth:
        raw_text = self.client._get_text("api/v1/health")
        if raw_text == "OK":
            return AICoreHealth(status="Online", raw_response=raw_text, message="AI-Core Engine is active.")
        return AICoreHealth(status="Degraded", raw_response=raw_text, message="Anomalous payload signature.")

    def ask_infrastructure(self, question: str) -> str:
        if not self.automation:
            return "Error: Automation Engine belum terikat."
            
        # 1. H10A — Bangun fakta murni JSON state
        context_builder = ContextBuilder(self.automation)
        context_data = context_builder.build_question_context(question)
        
        # 2. H10D — Suntikkan riwayat memori percakapan terakhir ke dalam paket fakta
        recent_history = self.memory.load_recent_history(limit=3)
        context_data["conversation_history"] = recent_history
        
        # 3. H10B — Satukan fakta + memori ke dalam template prompt
        prompt_builder = PromptBuilder()
        final_prompt = prompt_builder.build_prompt("analysis", context_data)
        
        # 4. H10C — Lontarkan ke adapter penalaran LLM Backend
        answer = self.backend.generate_reasoning(final_prompt)
        
        # 5. Simpan ke dalam memori jangka panjang jika pemanggilan sukses
        self.memory.save_turn(question, context_data, answer)
        return answer
