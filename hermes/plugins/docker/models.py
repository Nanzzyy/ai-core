from dataclasses import dataclass

@dataclass(slots=True)
class ContainerSummary:
    """Model kontrak internal Hermes untuk representasi ringkas kontainer Docker."""
    id: str
    name: str
    image: str
    state: str
