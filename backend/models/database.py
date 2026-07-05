# ─── Mock Database (قاعدة البيانات الوهمية) ──────────────────────────────────────────────────

MOCK_CLIENTS = {
    "omar@nexus.com": {
        "id": "cli-001",
        "email": "omar@nexus.com",
        "secret_code": "12345678",
        "name": "عمر فاروق",
        "token": "mock-token-omar-001"
    }
}

MOCK_PROJECTS = [
    {
        "id": "proj-001",
        "client_id": "cli-001",
        "name": "منصة Echo Creation المتكاملة",
        "description": "منصة إدارة محتوى متكاملة مع لوحة تحكم ذكية",
        "status": "active",
        "created_at": "2025-06-01T10:00:00Z",
        "updated_at": "2025-06-15T14:30:00Z"
    },
    {
        "id": "proj-002",
        "client_id": "cli-001",
        "name": "تطبيق الجوال - متجر إلكتروني",
        "description": "تطبيق تسوق متكامل لأنظمة iOS و Android",
        "status": "in_progress",
        "created_at": "2025-05-15T09:00:00Z",
        "updated_at": "2025-06-14T11:00:00Z"
    }
]

MOCK_TASKS = [
    {"id": "task-001", "project_id": "proj-001", "title": "هندسة قاعدة البيانات وتأسيس السيرفر", "status": "completed", "due_date": "2025-06-10", "created_at": "2025-06-01T10:00:00Z"},
    {"id": "task-002", "project_id": "proj-001", "title": "تصميم لوحة التحكم بنظام Glassmorphism العصري", "status": "completed", "due_date": "2025-06-15", "created_at": "2025-06-02T10:00:00Z"},
    {"id": "task-003", "project_id": "proj-001", "title": "تطوير واجهات API للمستخدمين", "status": "in_progress", "due_date": "2025-06-25", "created_at": "2025-06-05T10:00:00Z"},
    {"id": "task-004", "project_id": "proj-001", "title": "اختبار الأمان واختبار الاختراق", "status": "pending", "due_date": "2025-07-01", "created_at": "2025-06-10T10:00:00Z"},
    {"id": "task-005", "project_id": "proj-002", "title": "تصميم واجهة المستخدم للتطبيق", "status": "in_progress", "due_date": "2025-06-20", "created_at": "2025-05-15T09:00:00Z"},
    {"id": "task-006", "project_id": "proj-002", "title": "ربط التطبيق بواجهات الدفع", "status": "pending", "due_date": "2025-07-05", "created_at": "2025-05-20T09:00:00Z"},
]

MOCK_FILES = []
MOCK_MESSAGES = []

MOCK_SETTINGS = {
    "cli-001": {
        "client_id": "cli-001",
        "show_price": True,
        "allow_uploads": True,
        "show_completed_tasks": True,
        "is_suspended": False
    }
}

# ─── Helpers (مساعدات) ────────────────────────────────────────────────────────

def get_client_by_token(token: str):
    """
    Get client details using their authentication token
    الحصول على تفاصيل العميل باستخدام توكن المصادقة الخاص به
    """
    for c in MOCK_CLIENTS.values():
        if c["token"] == token:
            return c
    return None

def get_client_by_email(email: str):
    """
    Get client details using their email address
    الحصول على تفاصيل العميل باستخدام عنوان البريد الإلكتروني
    """
    return MOCK_CLIENTS.get(email)
