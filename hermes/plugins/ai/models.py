from dataclasses import dataclass

@dataclass(slots=True)
class AICoreHealth:
    """Kontrak murni representasi status kesehatan internal AI-Core Engine."""
    status: str
    raw_response: str
    message: str
