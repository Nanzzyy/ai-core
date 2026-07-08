import logging
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from app.routers import docker
from app.core.settings import get_settings
from app.exceptions.docker import ContainerNotFoundError, DockerEngineUnavailableError, DockerDomainError


settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
)

# ─── GLOBAL EXCEPTION HANDLERS ───

@app.exception_handler(ContainerNotFoundError)
async def container_not_found_handler(request: Request, exc: ContainerNotFoundError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": str(exc)}
    )

@app.exception_handler(DockerEngineUnavailableError)
async def docker_engine_unavailable_handler(request: Request, exc: DockerEngineUnavailableError):
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"detail": str(exc)}
    )

@app.exception_handler(DockerDomainError)
async def docker_domain_error_handler(request: Request, exc: DockerDomainError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": str(exc)}
    )

# Include Routers
app.include_router(docker.router, prefix=settings.API_PREFIX)

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    return {"status": "healthy", "version": settings.VERSION}
