from pydantic import BaseModel, Field

# ─── Pydantic Models (نماذج Pydantic) ────────────────────────────────────────────────

class LoginRequest(BaseModel):
    """
    Login Request Model
    نموذج طلب تسجيل الدخول
    """
    email: str
    secret_code: str

class ProjectCreate(BaseModel):
    """
    Project Creation Model
    نموذج إنشاء مشروع
    """
    client_id: str
    name: str = Field(..., max_length=200)
    description: str = Field(default="", max_length=1000)

class TaskCreate(BaseModel):
    """
    Task Creation Model
    نموذج إنشاء مهمة
    """
    project_id: str
    title: str = Field(..., max_length=200)

class TaskUpdate(BaseModel):
    """
    Task Update Model (status only)
    نموذج تحديث مهمة (الحالة فقط)
    """
    status: str

class MessageCreate(BaseModel):
    """
    Message Creation Model
    نموذج إنشاء رسالة
    """
    client_id: str
    project_id: str
    sender_type: str
    content: str
