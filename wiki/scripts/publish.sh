#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WIKI_DIR="$SCRIPT_DIR/../public"

echo "[publish] Rebuilding pages.json + pages.lite.json..."
python3 "$SCRIPT_DIR/build_registry.py" "$WIKI_DIR/pages" \
  --out "$WIKI_DIR/pages.json" \
  --out-lite "$WIKI_DIR/pages.lite.json"

# Sync local CSS extensions
LOCAL_SRC="$SCRIPT_DIR/../local"
LOCAL_DST="$WIKI_DIR/local"
if [ -d "$LOCAL_SRC" ]; then
  echo "[publish] Syncing wiki/local/ -> wiki/public/local/..."
  cp -r "$LOCAL_SRC"/. "$LOCAL_DST/"
fi

echo "[publish] Computing knowledge snapshot..."
python3 "$SCRIPT_DIR/compute_knowledge.py"

echo "[publish] Done. Please git add and commit."
