# Flask CC

A Flask starter template with user authentication, PostgreSQL, and multi-language support (English, Ukrainian, Spanish).

## Features

- User registration and login (Flask-Login, werkzeug password hashing)
- Protected dashboard route
- i18n via Flask-Babel (EN / UK / ES), language switcher persisted in session
- PostgreSQL in production, SQLite in-memory for tests
- Docker Compose setup

## Requirements

- Python 3.14+
- [uv](https://github.com/astral-sh/uv)
- Docker (optional, for production-like setup)

## Quick Start

```bash
# Install dependencies
uv sync

# Configure environment
cp .env.example .env
# Edit .env — set SECRET_KEY and DATABASE_URL

# Run dev server (creates DB tables automatically)
uv run python run.py
```

App available at `http://127.0.0.1:5000`.

## Docker

```bash
cp .env.example .env
docker compose up --build
```

Starts PostgreSQL + web service. App on `http://127.0.0.1:5000`.

## Testing

```bash
uv run pytest                        # all tests
uv run pytest tests/test_auth.py     # single file
uv run pytest -k "test_login"        # single test
```

Tests use SQLite in-memory — no external DB needed.

## Code Quality

```bash
uv run ruff check .    # lint
uv run ruff format .   # format
uv run pyright app/    # type check
```

## Localization

Translation files live in `app/translations/<locale>/LC_MESSAGES/`.

```bash
scripts/i18n_extract.sh       # extract strings → messages.pot
scripts/i18n_update.sh        # update .po catalogs
scripts/i18n_compile.sh       # compile .po → .mo
scripts/i18n_sync.sh          # full cycle (extract + update + compile)
scripts/i18n_add_locale.sh fr # add new locale
```

After adding a locale, register it in `SUPPORTED_LOCALES` in `app/__init__.py`.

## Environment Variables

| Variable | Default | Description |

|----------|---------|-------------|
| `SECRET_KEY` | `dev` | Flask secret key |
| `DATABASE_URL` | `sqlite:///:memory:` | SQLAlchemy DB URI |
| `APP_HOST` | `127.0.0.1` | Bind host (Docker only) |
| `APP_PORT` | `5000` | Bind port (Docker only) |

## Project Structure

```bash
app/
  __init__.py        # app factory, extensions, locale selector
  models.py          # User model
  auth/              # register, login, logout blueprint
  main/              # index, dashboard, language switcher blueprint
  templates/         # Jinja2 templates
  translations/      # .po/.mo files per locale
scripts/             # i18n helper scripts
tests/               # pytest suite
run.py               # entrypoint (creates tables, starts server)
```
