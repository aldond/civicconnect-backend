# CivicConnect Backend

REST API for **CivicConnect – Smart Citizen Reporting & Engagement Platform**, a university Software Engineering project for citizens and public institutions in Albania.

> Vision: *Connecting Citizens, Institutions, and Communities through Technology.*

The backend handles authentication, role-based access control, report workflows, moderation, institution assignment, notifications, analytics, and all database operations. The mobile app and web dashboard talk to it only through this REST API.

## Status

Early setup. Implemented so far: project structure, a health endpoint, configuration, CI. Everything else is **planned** and tracked on the Trello board (cards DEV-01 to DEV-08).

## Tech stack

| Area | Technology |
|---|---|
| Language | Python 3.13 |
| API | FastAPI, Pydantic |
| Database | PostgreSQL via SQLAlchemy, migrations with Alembic |
| Auth | JWT (access + refresh), Argon2id password hashing |
| External services | Google Maps, Firebase Cloud Messaging, Cloudinary (mock fallbacks when keys are missing) |
| Architecture | Client-server, modular monolith |

Exact package versions are pinned in `requirements.txt`.

## Project structure

```
app/
  api/routes/        HTTP endpoints per module
  api/dependencies/  auth and permission dependencies
  core/              config, security, permissions
  models/            SQLAlchemy models
  schemas/           Pydantic schemas
  services/          business logic (status workflow, moderation, ...)
  repositories/      database access
  middleware/        rate limiting, error handling
  database/          session and engine setup
  main.py            application entry point
migrations/          Alembic migrations
tests/               pytest tests
```

## Getting started

Prerequisites: Python 3.13, PostgreSQL.

```bash
git clone https://github.com/aldond/civicconnect-backend.git
cd civicconnect-backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then edit values
uvicorn app.main:app --reload
```

- API docs (Swagger): http://localhost:8000/docs
- Health check: http://localhost:8000/api/health

Database creation, migrations, and seed data instructions will be added with card DEV-02.

## Tests and linting

```bash
pytest
ruff check .
```

## Git workflow

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: never commit to `main`, branch from `develop` as `feature/<name>`, open a pull request, get a review.

## Related

- Frontend repository: https://github.com/aldond/civicconnect-mobile
- Project board: https://trello.com/b/jJpDclbF/civicconnect-software-engineering-project

## Security

Never commit `.env` files or real credentials. Use `.env.example` for placeholders only.
