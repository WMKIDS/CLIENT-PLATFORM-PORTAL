from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from typing import Optional
from datetime import datetime
import uuid
from models.database import MOCK_FILES

router = APIRouter()

# ─── Files Endpoints (مسارات الملفات) ──────────────────────────────────────────────────

@router.get("")
async def get_files(project_id: Optional[str] = None):
    """
    Get a list of all files or files specific to a project
    الحصول على قائمة بجميع الملفات أو الملفات الخاصة بمشروع معين
    """
    if project_id:
        return [f for f in MOCK_FILES if f["project_id"] == project_id]
    return MOCK_FILES

@router.post("/upload")
async def upload_file(
    client_id: str = Form(...),
    project_id: str = Form(...),
    file: UploadFile = File(...)
):
    """
    Upload a new file
    رفع ملف جديد
    """
    contents = await file.read()
    new_file = {
        "id": f"file-{uuid.uuid4().hex[:8]}",
        "client_id": client_id,
        "project_id": project_id,
        "filename": file.filename,
        "file_size": len(contents),
        "file_type": file.content_type or "application/octet-stream",
        "public_url": f"/static/uploads/{file.filename}",
        "uploaded_at": datetime.utcnow().isoformat() + "Z"
    }
    MOCK_FILES.append(new_file)
    return new_file

@router.delete("/{file_id}")
async def delete_file(file_id: str):
    """
    Delete a file
    حذف ملف
    """
    for i, f in enumerate(MOCK_FILES):
        if f["id"] == file_id:
            return MOCK_FILES.pop(i)
    raise HTTPException(status_code=404, detail="الملف غير موجود")
