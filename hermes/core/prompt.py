import os
import json

class PromptBuilder:
    """Mesin pengelola template prompt terisolasi dari kode murni Python (H10B)."""
    def __init__(self, template_dir: str = "/opt/ai-core/hermes/prompts"):
        self.template_dir = template_dir

    def build_prompt(self, template_name: str, context: dict) -> str:
        """Membaca berkas markdown dan menyuntikkan payload data kontekstual."""
        file_path = os.path.join(self.template_dir, f"{template_name}.md")
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Template prompt '{template_name}.md' tidak ditemukan di {self.template_dir}")
            
        with open(file_path, "r", encoding="utf-8") as f:
            template_content = f.read()
            
        # Transformasikan data JSON ke format string teks rapi untuk dikonsumsi LLM
        context_string = json.dumps(context, indent=2)
        
        # Eksekusi substitusi placeholder template
        final_prompt = template_content.replace("{{CONTEXT_JSON}}", context_string)
        final_prompt = final_prompt.replace("{{USER_QUESTION}}", context.get("question", ""))
        
        return final_prompt
