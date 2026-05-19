#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
WIKI_DIR="$PROJECT_ROOT/docs/wiki"

echo "[publish] Rebuilding pages.json + pages.lite.json..."
python3 "$SCRIPT_DIR/build_registry.py" "$WIKI_DIR/pages" \
  --out "$WIKI_DIR/pages.json" \
  --out-lite "$WIKI_DIR/pages.lite.json"

echo "[publish] Computing knowledge snapshot..."
python3 "$SCRIPT_DIR/compute_knowledge.py"

echo "[publish] Done. Please git add and commit."
