# NexusCRM - Client Portal Platform

A modular FastAPI application for a client portal.
تطبيق FastAPI المعياري لبوابة العملاء.

## Structure (الهيكل)
- `backend/`: Python backend logic
  - `main.py`: Main entry point (نقطة الدخول الرئيسية)
  - `api/`: Modular API routers (مسارات الواجهة البرمجية)
  - `models/`: Database mocks and Pydantic schemas (النماذج وقاعدة البيانات)
- `templates/`: HTML templates (قوالب HTML)
- `static/`: CSS and JS files (ملفات CSS و JS)
- `supabase_schema.sql`: Database schema details (مخطط قاعدة البيانات)

## How to run (كيفية التشغيل)
1. Install dependencies: `pip install -r backend/requirements.txt`
   قم بتثبيت الحزم المطلوبة.
2. Run the server: `cd backend && python main.py` (or `uvicorn main:app --reload`)
   شغل السيرفر.
3. Open `http://127.0.0.1:8000` in your browser.
   افتح الرابط في المتصفح.