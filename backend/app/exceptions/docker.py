class DockerDomainError(Exception):
    """Base exception untuk seluruh domain internal Docker Manager."""
    pass

class ContainerNotFoundError(DockerDomainError):
    """Exception yang dilemparkan ketika kontainer target tidak eksis di host."""
    pass

class DockerEngineUnavailableError(DockerDomainError):
    """Exception ketika soket atau daemon Docker mati/tidak merespons."""
    pass
