# User Service

Run locally (PowerShell):

```powershell
cd "d:\AI Projects\ToDo\user-service"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8002
```

Endpoints:
- GET /health
- GET / -> basic root

Notes:
- Configure `DATABASE_URL` in `.env` or environment before running.
- Alembic migrations will be added under Story 1-3.
