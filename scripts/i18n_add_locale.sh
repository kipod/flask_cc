#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

LOCALE="${1:-}"
if [[ -z "$LOCALE" ]]; then
    echo "Usage: $0 <locale>"
    echo "Example: $0 fr"
    exit 1
fi

if [[ ! -f messages.pot ]]; then
    echo "messages.pot not found — run i18n_extract.sh first"
    exit 1
fi

echo "Initializing locale '$LOCALE'..."
uv run pybabel init -i messages.pot -d app/translations -l "$LOCALE"
echo "Done → app/translations/$LOCALE/LC_MESSAGES/messages.po"
echo ""
echo "Next steps:"
echo "  1. Add '$LOCALE' to SUPPORTED_LOCALES in app/__init__.py"
echo "  2. Translate strings in app/translations/$LOCALE/LC_MESSAGES/messages.po"
echo "  3. Run scripts/i18n_compile.sh"
