import os
import traceback
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from api import auth, projects, tasks, files, messages, settings
from models.database import MOCK_TASKS, MOCK_CLIENTS, MOCK_SETTINGS

app = FastAPI(title="NexusCRM - Client Portal Platform")

# ─── CORS Middleware (إعدادات CORS) ────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Directory Setup (إعداد المجلدات) ────────────────────────────────────────────────
current_dir = os.path.dirname(os.path.realpath(__file__))
root_dir = os.path.abspath(os.path.join(current_dir, ".."))
templates_dir = os.path.join(root_dir, "templates")
static_dir = os.path.join(root_dir, "static")

app.mount("/static", StaticFiles(directory=static_dir), name="static")

def _render_html(name: str) -> str:
    """
    Helper to render HTML files directly to avoid Jinja cache issues
    مساعد لعرض ملفات HTML مباشرة لتجنب مشاكل ذاكرة التخزين المؤقت في Jinja
    """
    path = os.path.join(templates_dir, name)
    if not os.path.exists(path):
        return f"<h1 style='color:white;text-align:center;'>خطأ: ملف {name} غير موجود</h1>"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# ─── Routes: Pages (مسارات الصفحات) ──────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
@app.get("/login", response_class=HTMLResponse)
async def login_page():
    return HTMLResponse(content=_render_html("client_login.html"))

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page():
    return HTMLResponse(content=_render_html("client_dashboard.html"))

# ─── Include API Routers (تضمين مسارات الواجهة البرمجية) ──────────────────────────

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(projects.router, prefix="/api/projects", tags=["Projects"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["Tasks"])
app.include_router(files.router, prefix="/api/files", tags=["Files"])
app.include_router(messages.router, prefix="/api/messages", tags=["Messages"])
app.include_router(settings.router, prefix="/api/settings", tags=["Settings"])

# ─── Old endpoint (backward compatibility) (نقطة النهاية القديمة) ────────────────────

@app.get("/api/project-data")
async def get_project_data():
    """
    Backward compatibility endpoint for older frontend versions
    مسار للتوافق مع الإصدارات الأقدم من الواجهة الأمامية
    """
    total = len(MOCK_TASKS)
    completed = sum(1 for t in MOCK_TASKS if t["status"] == "completed")
    progress = int((completed / total) * 100) if total > 0 else 0
    return JSONResponse(content={
        "client": MOCK_CLIENTS["omar@nexus.com"],
        "tasks": MOCK_TASKS,
        "settings": MOCK_SETTINGS["cli-001"],
        "progress": progress
    })

# ─── Error Handler (معالج الأخطاء) ──────────────────────────────────────────────────

@app.exception_handler(Exception)
async def catch_all_errors(request: Request, exc: Exception):
    error_msg = traceback.format_exc()
    html_error = f"""
    <html dir="ltr">
    <body style="background:#0b0f19; color:#ff4444; padding:2rem; font-family:monospace; font-size:16px;">
        <h2 style="color:white;">Error Details:</h2>
        <pre style="background:#000; padding:1.5rem; border-left:4px solid #ff4444; overflow-x:auto;">{error_msg}</pre>
    </body>
    </html>
    """
    return HTMLResponse(content=html_error, status_code=500)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
