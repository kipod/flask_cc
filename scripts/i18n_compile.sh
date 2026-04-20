#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

echo "Compiling .po → .mo..."
uv run pybabel compile -d app/translations
echo "Done"
