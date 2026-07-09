import time
from plugins.ai.services.system import SystemService
from core.exceptions import HermesError

class AICorePlugin:
    name = "ai"
    version = "1.0.0"
    description = "AI-Core backend orchestration and reasoning engine link"
    status = "Ready"
    mode = "Read"

    def __init__(self, system: SystemService):
        self.system_service = system

    def execute(self, args: list[str]) -> None:
        if not args:
            print(f"Plugin: {self.name} (v{self.version}) - {self.description}")
            print("Usage: hermes ai <command> [args] or hermes ask \"<question>\"")
            print("Commands: health")
            return

        command = args[0]
        try:
            if command == "health":
                self._handle_health()
            else:
                print(f"Unknown AI-Core subcommand: '{command}'")
        except HermesError as e:
            print(f"AI-Core Operational Error: {str(e)}")

    def ask(self, question: str) -> None:
        """Pintu eksekusi utama perintah global hermes ask."""
        print(f"Hermes AI Assistant 🧠 — Processing Deep Reasoning Analysis...")
        print("-" * 75)
        start_time = time.time()
        try:
            answer = self.system_service.ask_infrastructure(question)
            print(answer)
            latency = time.time() - start_time
            print("-" * 75)
            print(f"Reasoning completed in {latency:.2f}s.")
        except Exception as e:
            print(f"✗ Gagal memproses penalaran: {str(e)}")

    def _handle_health(self) -> None:
        print("Mengevaluasi koordinasi AI-Core Engine Link...")
        try:
            health = self.system_service.check_health()
            print(f"\nProvider : AI-Core Engine Backend")
            print(f"Status   : {health.status}")
            print(f"Message  : {health.message}")
        except Exception as e:
            print(f"\nProvider : AI-Core Engine Backend\nStatus   : Offline\nError    : {str(e)}")

    def ping(self) -> int:
        start = time.time()
        self.system_service.check_health()
        return int((time.time() - start) * 1000)
