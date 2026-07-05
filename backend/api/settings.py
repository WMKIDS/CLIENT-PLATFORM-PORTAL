from fastapi import APIRouter
from models.database import MOCK_SETTINGS

router = APIRouter()

# ─── Settings Endpoints (مسارات الإعدادات) ──────────────────────────────────────────────

@router.get("/{client_id}")
async def get_settings(client_id: str):
    """
    Get settings for a specific client
    الحصول على إعدادات عميل معين
    """
    settings = MOCK_SETTINGS.get(client_id, {
        "client_id": client_id,
        "show_price": True,
        "allow_uploads": True,
        "show_completed_tasks": True,
        "is_suspended": False
    })
    return settings
