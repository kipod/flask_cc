#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

echo "Extracting translatable strings..."
uv run pybabel extract -F babel.cfg -o messages.pot .
echo "Done → messages.pot"
