#!/usr/bin/env bash
# Start Memex Wiki local server (foreground, Ctrl+C to stop)
#
# Usage:
#   ./wiki/wiki.sh          # Default port 1453
#   ./wiki/wiki.sh 9001     # Specify port

set -euo pipefail

PORT="${1:-1453}"
WIKI_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PUBLIC_DIR="$WIKI_ROOT/public"
REGISTRY_SCRIPT="$WIKI_ROOT/scripts/build_registry.py"
SERVE_SCRIPT="$WIKI_ROOT/server/serve.js"

for f in "$PUBLIC_DIR" "$REGISTRY_SCRIPT" "$SERVE_SCRIPT"; do
  if [[ ! -e "$f" ]]; then
    echo "Error: not found: $f" >&2; exit 1
  fi
done
if ! command -v node >/dev/null 2>&1; then
  echo "Error: node not found, please install Node.js" >&2; exit 1
fi

echo "[1/3] Rebuilding pages.json + pages.lite.json..."
python3 "$REGISTRY_SCRIPT" "$PUBLIC_DIR/pages" --out "$PUBLIC_DIR/pages.json" --out-lite "$PUBLIC_DIR/pages.lite.json"

echo "[2/3] Rebuilding backlinks.json..."
python3 "$WIKI_ROOT/scripts/build_backlinks.py"

echo "[3/3] Starting local server (port $PORT)..."
exec node "$SERVE_SCRIPT" "$PUBLIC_DIR" "$PORT"
