from fastapi import APIRouter
from typing import Optional
from datetime import datetime
import uuid
from models.schemas import ProjectCreate
from models.database import MOCK_PROJECTS

router = APIRouter()

# ─── Projects Endpoints (مسارات المشاريع) ───────────────────────────────────────────────

@router.get("")
async def get_projects(client_id: Optional[str] = None):
    """
    Get a list of all projects or projects specific to a client
    الحصول على قائمة بجميع المشاريع أو المشاريع الخاصة بعميل معين
    """
    if client_id:
        return [p for p in MOCK_PROJECTS if p["client_id"] == client_id]
    return MOCK_PROJECTS

@router.post("")
async def create_project(data: ProjectCreate):
    """
    Create a new project
    إنشاء مشروع جديد
    """
    new_project = {
        "id": f"proj-{uuid.uuid4().hex[:8]}",
        "client_id": data.client_id,
        "name": data.name,
        "description": data.description,
        "status": "active",
        "created_at": datetime.utcnow().isoformat() + "Z",
        "updated_at": datetime.utcnow().isoformat() + "Z"
    }
    MOCK_PROJECTS.append(new_project)
    return new_project
