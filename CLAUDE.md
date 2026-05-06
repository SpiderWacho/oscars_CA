# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Activate the virtual environment
source venv/bin/activate

# Run the API server (once main.py exists)
uvicorn app.main:app --reload

# Install dependencies
pip install -r requirements.txt   # once created; currently install from venv
```

No test runner, linter, or build tool is configured yet.

## Architecture

This is a FastAPI web API for managing Oscar film data, following **Clean Architecture / Domain-Driven Design**. The intended layer structure is:

```
app/
  domain/
    entities/       # Pydantic domain models (no ORM coupling)
    repositories/   # Abstract repository interfaces (data access contracts)
  infrastructure/   # (planned) SQLAlchemy implementations of repositories
  services/         # (planned) Business logic between routes and repositories
  routes/           # (planned) FastAPI route handlers
  main.py           # (planned) FastAPI app entry point
data/
  oscars.csv        # 1.4 MB Oscar nominations dataset (1927–2024)
```

### Domain Layer

**Entities** (`app/domain/entities/`) are plain Pydantic models — not SQLAlchemy models. They are the canonical data structures throughout the app:
- `User` — id, email, username, password_hash
- `Film` — id, title, year
- `Category` — id, name
- `WatchlistEntry` — film_id, user_id, rating, added_date, note, status (`WatchStatus` enum: `PENDING`, `WATCHED`, `WANT_TO_WATCH`)
- `Person`, `Nomination` — empty placeholders

**Repositories** (`app/domain/repositories/`) define abstract interfaces. 

### Key dependencies (installed in venv)

- FastAPI 0.135.2 + Uvicorn 0.42.0 — web framework and ASGI server
- Pydantic 2.12.5 — entity validation
- SQLAlchemy 2.0.48 — ORM (not yet wired up)
- PyJWT 2.12.1 — JWT auth (not yet implemented)
- Python 3.12.3
