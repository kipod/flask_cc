#!/usr/bin/env bash
# Full cycle: extract → update → compile
set -euo pipefail

cd "$(dirname "$0")/.."

echo "[1/3] Extracting..."
uv run pybabel extract -F babel.cfg -o messages.pot .

echo "[2/3] Updating catalogs..."
uv run pybabel update -i messages.pot -d app/translations

echo "[3/3] Compiling..."
uv run pybabel compile -d app/translations

echo "Sync complete"
