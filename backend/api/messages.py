from fastapi import APIRouter
from typing import Optional
from datetime import datetime
import uuid
from models.schemas import MessageCreate
from models.database import MOCK_MESSAGES

router = APIRouter()

# ─── Messages Endpoints (مسارات الرسائل) ────────────────────────────────────────────────

@router.get("")
async def get_messages(project_id: Optional[str] = None):
    """
    Get a list of all messages or messages specific to a project
    الحصول على قائمة بجميع الرسائل أو الرسائل الخاصة بمشروع معين
    """
    if project_id:
        return [m for m in MOCK_MESSAGES if m["project_id"] == project_id]
    return MOCK_MESSAGES

@router.post("")
async def send_message(data: MessageCreate):
    """
    Send a new message
    إرسال رسالة جديدة
    """
    new_msg = {
        "id": f"msg-{uuid.uuid4().hex[:8]}",
        "client_id": data.client_id,
        "project_id": data.project_id,
        "sender_type": data.sender_type,
        "content": data.content,
        "is_read": False,
        "created_at": datetime.utcnow().isoformat() + "Z"
    }
    MOCK_MESSAGES.append(new_msg)
    return new_msg
