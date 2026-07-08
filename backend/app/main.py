from fastapi import FastAPI
from app.routers.health import router as health_router
from app.core.settings import get_settings

settings = get_settings()
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)

app.include_router(
    health_router,
    prefix=settings.API_PREFIX
)

@app.get("/")
async def root():
    return {
        "service": settings.APP_NAME,
        "version": settings.VERSION
    }
