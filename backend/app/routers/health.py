from fastapi import APIRouter
from app.services.system_service import SystemService

router = APIRouter()

@router.get("/health", tags=["System"])
async def health():
    return SystemService.health()
