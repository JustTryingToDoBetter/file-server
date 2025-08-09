# Family Cloud Server (Backend)

Backend-only FastAPI service for secure file storage, folders, and sharing. Comes with JWT auth, file upload/download, optional Prometheus metrics, and a clean Docker setup. Built to be shown as a **backend project**—no frontend needed.

## Features
- JWT authentication (register/login)
- Upload, list, download files per user
- Create nested folders and share files/folders with other users
- Health check at `/health`
- Optional Prometheus metrics at `/metrics`
- SQLAlchemy ORM with Pydantic schemas
- Alembic scaffolding (or simple SQLite bootstrap)

## Architecture (High-level)
Client (curl / Swagger) -> FastAPI -> Services -> Repos (SQLAlchemy) -> DB (SQLite/Postgres)
-> Storage (local / uploads/)

## Stack
- Python 3.11, FastAPI, Uvicorn
- SQLAlchemy, Alembic
- JWT (PyJWT / `python-jose`), Passlib
- Prometheus client (optional)

## Project Layout

app/
main.py            # FastAPI app
api/               # routers (auth, files, folders, shares, health)
models.py          # SQLAlchemy models
schemas.py         # Pydantic models
database.py        # Session, engine, Base
security.py        # JWT helpers
services/          # business logic
utils/             # helpers (mime checks, path safety)
deps.py            # FastAPI deps (get_db, get_current_user)

alembic/             # migrations (optional)
uploads/             # user files (ignored from VCS)
requirements.txt
Dockerfile
docker-compose.yml
pytest.ini
.tests/ or tests/    # pytest suite

> **Assumptions & TODOs**
> - Endpoints are assumed as below. If yours differ, update the table and test constants.
> - If you stick with SQLite, Alembic is optional. For Postgres, use Alembic migrations.

## API Endpoints (assumed)

| Area   | Method | Path                        | Notes |
|--------|--------|-----------------------------|-------|
| Auth   | POST   | `/auth/register`            | `{email, password}` -> `201 Created`
| Auth   | POST   | `/auth/login`               | `{email, password}` -> `{access_token}`
| Files  | POST   | `/files/upload`             | `multipart/form-data` with `file`
| Files  | GET    | `/files`                    | List files for current user
| Files  | GET    | `/files/{file_id}/download` | Download a file you own or that’s shared with you
| Folder | POST   | `/folders`                  | Create folder (name, parent_id)
| Share  | POST   | `/shares`                   | Share file/folder with another user (resource_id, type, target_user_id)
| Health | GET    | `/health`                   | Returns `{status: "ok"}`
| Metrics| GET    | `/metrics`                  | Prometheus exposition (optional)

## Quickstart

### 1) Run locally (SQLite)
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt

# Copy the sample and edit values
cp .env.example .env

# Start API
uvicorn app.main:app --reload --port 8000

