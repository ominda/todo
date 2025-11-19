Project service (dev scaffold)

This service implements project CRUD and associations for the ToDo app.

Dev notes:
- Uses an in-memory store for rapid development and tests.
- JWT-based auth dependency expects an Authorization: Bearer <token> header and uses the same token structure as other services.
# Project Service

Run locally (PowerShell):

```powershell
cd "d:\AI Projects\ToDo\project-service"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8003
```

Endpoints:
- GET /health
- GET / -> basic root

Notes:
- Configure `DATABASE_URL` in `.env` or environment before running.
- Alembic migrations will be added under Story 1-3.
