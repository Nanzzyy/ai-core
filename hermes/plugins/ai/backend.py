import json
from core.settings import settings
from core.http import HTTPTransport
from core.logger import logger
from core.exceptions import ProviderUnavailableError

class AIBackendAdapter:
    """Adaptor Generik untuk komunikasi dengan AI Reasoning Engine Backend (H10C)."""
    def __init__(self):
        logger.info("Inisialisasi AI Backend Adapter via Shared HTTPTransport...")
        # Menembak base URL lokal milik AI-Core / Coolify engine
        self.transport = HTTPTransport(base_url=settings.docker_api_url)

    def generate_reasoning(self, final_prompt: str) -> str:
        """Mengirimkan prompt kompilasi ke endpoint LLM Backend."""
        # Gunakan endpoint chat API standar. Sesuaikan path jika AI-Core memakai rute khusus seperti /api/v1/chat/completions
        path = "/api/v1/chat/completions"
        
        payload = {
            "model": "local-reasoning", # Identifikasi model internal AI-Core Anda
            "messages": [
                {"role": "user", "content": final_prompt}
            ],
            "temperature": 0.1 # Menjaga agar tingkat deterministik jawaban sangat ketat
        }
        
        logger.debug(f"Mengirimkan payload prompt ke AI Backend Adapter -> {path}")
        
        # Eksekusi post request via backbone HTTPTransport terpusat
        try:
            # Karena shared HTTPTransport kita baru di-supply metode get(), kita gunakan client murni internal
            # atau kita lakukan pemanggilan bypass via client pool HTTPTransport
            headers = {"Content-Type": "application/json", "Accept": "application/json"}
            response = self.transport.client.post(f"{self.transport.base_url}/{path.lstrip('/')}", json=payload, headers=headers)
            
            # Jika terkena redirect 302 lagi (Coolify Auth Barrier), kita intercept dengan rapi
            if response.status_code in [302, 301]:
                raise ProviderUnavailableError("AI Backend terhadang barikade autentikasi (Redirect 302 ke /login).")
                
            response.raise_for_status()
            res_json = response.json()
            
            # Parsing standarisasi response OpenAI/Ollama compatible format
            return res_json["choices"][0]["message"]["content"].strip()
            
        except Exception as e:
            logger.error(f"Gagal mendapatkan hasil dari AI Backend Adapter: {str(e)}")
            raise ProviderUnavailableError(f"AI Backend tidak merespons alur reasoning: {str(e).split('\n')[0]}")

    def close(self) -> None:
        self.transport.close()
