# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install deps
uv sync

# Run dev server (creates tables via run.py)
uv run python run.py

# Run with Docker (PostgreSQL)
cp .env.example .env
docker compose up --build

# Tests
uv run pytest                          # all tests
uv run pytest tests/test_auth.py       # single file
uv run pytest -k "test_login"          # single test by name

# Lint / format
uv run ruff check .
uv run ruff format .

# Type check
uv run pyright app/

# i18n — use scripts in scripts/
scripts/i18n_sync.sh              # extract + update + compile
scripts/i18n_add_locale.sh <loc>  # init new locale
```

## Architecture

**App factory** in `app/__init__.py` — `create_app(config)` initializes extensions (SQLAlchemy, LoginManager, Babel) and registers blueprints. Pass a config dict to override settings (used by tests).

**Blueprints**: `app/auth` (register/login/logout) and `app/main` (index redirect, dashboard, language switcher). Each blueprint has its own `routes.py` and `forms.py`.

**Database**: SQLAlchemy. Dev/test defaults to `sqlite:///:memory:`; production uses `DATABASE_URL` env var (PostgreSQL via compose). Tables created at startup in `run.py`. No migrations configured yet.

**Auth**: Flask-Login with `User` model in `app/models.py`. Passwords hashed via werkzeug. `load_user` loader in models.

**i18n**: Flask-Babel with locales `en`, `uk`, `es`. Locale resolved from `session["lang"]` then `Accept-Language` header. Language switching via `/set-language/<lang>` route. Translated strings use `_()` / `_l()`.

**Tests**: `conftest.py` uses `session`-scoped app fixture with SQLite in-memory, CSRF disabled. `reset_db` fixture (autouse) recreates schema per test. Key fixtures: `client`, `existing_user`.

**Type checking**: pyright strict on `app/`; tests excluded. `reportUntypedFunctionDecorator` off for Flask/SQLAlchemy decorator compatibility.

**i18n scripts**: `scripts/` contains helpers for the full pybabel workflow. After adding a locale with `i18n_add_locale.sh`, register it in `SUPPORTED_LOCALES` in `app/__init__.py`.

## Environment

Copy `.env.example` to `.env`. Required vars: `SECRET_KEY`, `DATABASE_URL`. Dev fallbacks: `SECRET_KEY="dev"`, DB = SQLite in-memory.
