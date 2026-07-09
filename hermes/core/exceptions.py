class HermesError(Exception):
    """Base exception untuk seluruh error yang terjadi di ekosistem Hermes."""
    pass

class ProviderUnavailableError(HermesError):
    """Dilempar saat REST API atau sirkuit upstream provider terputus."""
    pass

class ResourceNotFoundError(HermesError):
    """Dilempar saat entitas (seperti container/tunnel) tidak ditemukan di sisi provider."""
    pass
