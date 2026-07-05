from fastapi import APIRouter, HTTPException
from typing import Optional
from datetime import datetime
import uuid
from models.schemas import TaskCreate, TaskUpdate
from models.database import MOCK_TASKS

router = APIRouter()

# ─── Tasks Endpoints (مسارات المهام) ──────────────────────────────────────────────────

@router.get("")
async def get_tasks(project_id: Optional[str] = None):
    """
    Get a list of all tasks or tasks specific to a project
    الحصول على قائمة بجميع المهام أو المهام الخاصة بمشروع معين
    """
    if project_id:
        return [t for t in MOCK_TASKS if t["project_id"] == project_id]
    return MOCK_TASKS

@router.post("")
async def create_task(data: TaskCreate):
    """
    Create a new task
    إنشاء مهمة جديدة
    """
    new_task = {
        "id": f"task-{uuid.uuid4().hex[:8]}",
        "project_id": data.project_id,
        "title": data.title,
        "status": "pending",
        "due_date": None,
        "created_at": datetime.utcnow().isoformat() + "Z"
    }
    MOCK_TASKS.append(new_task)
    return new_task

@router.patch("/{task_id}")
async def update_task(task_id: str, data: TaskUpdate):
    """
    Update task status
    تحديث حالة المهمة
    """
    for t in MOCK_TASKS:
        if t["id"] == task_id:
            t["status"] = data.status
            return t
    raise HTTPException(status_code=404, detail="المهمة غير موجودة")

@router.delete("/{task_id}")
async def delete_task(task_id: str):
    """
    Delete a task
    حذف مهمة
    """
    for i, t in enumerate(MOCK_TASKS):
        if t["id"] == task_id:
            return MOCK_TASKS.pop(i)
    raise HTTPException(status_code=404, detail="المهمة غير موجودة")
