# Backend — FastAPI

Quick start:

1. Create virtual env: `python -m venv .venv` and activate it.
2. Install: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set `MONGODB_URI` and `SECRET_KEY`.
4. Run: `uvicorn app.main:app --reload --port 8000`

Swagger UI: http://localhost:8000/docs
