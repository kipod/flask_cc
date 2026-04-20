#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

if [[ ! -f messages.pot ]]; then
    echo "messages.pot not found — run i18n_extract.sh first"
    exit 1
fi

echo "Updating translation catalogs..."
uv run pybabel update -i messages.pot -d app/translations
echo "Done — edit .po files in app/translations/, then run i18n_compile.sh"
