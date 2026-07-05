from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from models.schemas import LoginRequest
from models.database import get_client_by_email

router = APIRouter()

# ─── Auth Endpoints (مسارات المصادقة) ───────────────────────────────────────────────────

@router.post("/login")
async def login(req: LoginRequest):
    """
    Login endpoint to authenticate the client
    مسار تسجيل الدخول لمصادقة العميل
    """
    client = get_client_by_email(req.email)
    if not client or client["secret_code"] != req.secret_code:
        raise HTTPException(status_code=401, detail="البريد الإلكتروني أو رمز الدخول غير صحيح")
    return JSONResponse(content={
        "token": client["token"],
        "client": {
            "id": client["id"],
            "name": client["name"],
            "email": client["email"]
        }
    })

@router.post("/logout")
async def logout():
    """
    Logout endpoint
    مسار تسجيل الخروج
    """
    return JSONResponse(content={"message": "تم تسجيل الخروج بنجاح"})
